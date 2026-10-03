import { render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { beforeEach, expect, it, vi } from "vitest";
import CasesPage from "../app/page";
import { serviceFetch } from "../lib/services";

vi.mock("../lib/services", () => ({ serviceFetch: vi.fn() }));

const cases = [
  { id: "case-1", title: "VPN issue", description: "Connection drops during calls", status: "open", created_at: "2026-09-28T12:00:00Z" },
  { id: "case-2", title: "Printer issue", description: "Paper feed repaired", status: "resolved", created_at: "2026-09-27T12:00:00Z" },
];

beforeEach(() => vi.resetAllMocks());

it("loads the existing API and connects description search, status filters, sorting, and detail links", async () => {
  vi.mocked(serviceFetch).mockResolvedValue(Response.json(cases));
  render(await CasesPage());
  const user = userEvent.setup();

  expect(serviceFetch).toHaveBeenCalledWith("case", "/cases");
  expect(screen.getByText("Connection drops during calls")).toBeInTheDocument();
  expect(screen.getByRole("link", { name: "Open VPN issue" })).toHaveAttribute("href", "/cases/case-1");
  await user.selectOptions(screen.getByLabelText("Sort by"), "oldest");
  expect(screen.getAllByRole("article")[0]).toHaveTextContent("Printer issue");
  await user.type(screen.getByLabelText("Search cases"), "drops");
  expect(screen.queryByText("Printer issue")).not.toBeInTheDocument();
  await user.click(screen.getByRole("button", { name: "Clear search" }));
  await user.click(screen.getByRole("tab", { name: /resolved/i }));
  expect(screen.queryByText("VPN issue")).not.toBeInTheDocument();
  await user.type(screen.getByLabelText("Search cases"), "nothing matches");
  expect(screen.getByText("No matching cases")).toBeInTheDocument();
  await user.click(screen.getByRole("button", { name: "Reset filters" }));
  expect(screen.getAllByRole("article")).toHaveLength(2);
});

it("distinguishes a valid empty list from a service failure", async () => {
  vi.mocked(serviceFetch).mockResolvedValue(Response.json([]));
  render(await CasesPage());
  expect(screen.getByText("No cases yet")).toBeInTheDocument();
  expect(screen.queryByRole("alert")).not.toBeInTheDocument();
});

it.each([
  ["HTTP failure", () => Promise.resolve(new Response("internal details", { status: 500 }))],
  ["network failure", () => Promise.reject(new Error("private internal address"))],
  ["invalid JSON", () => Promise.resolve(new Response("not JSON"))],
  ["invalid case data", () => Promise.resolve(Response.json([{ id: null }]))],
] as const)("shows a safe error for %s", async (_name, response) => {
  vi.mocked(serviceFetch).mockImplementation(response);
  render(await CasesPage());
  expect(screen.getByRole("alert")).toHaveTextContent("Could not load cases");
  expect(screen.queryByText("No cases yet")).not.toBeInTheDocument();
  expect(screen.getByRole("alert")).not.toHaveTextContent(/internal|private/);
});
