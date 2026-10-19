import { render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { afterEach, beforeEach, expect, it, vi } from "vitest";
import CasesPage from "../app/page";

vi.mock("../lib/authenticated-fetch", () => ({
  authenticatedFetch: (input: RequestInfo | URL, init?: RequestInit) => fetch(input, init),
}));

const cases = [
  { id: "case-1", title: "VPN issue", description: "Connection drops during calls", status: "open", created_at: "2026-09-28T12:00:00Z" },
  { id: "case-2", title: "Printer issue", description: "Paper feed repaired", status: "resolved", created_at: "2026-09-27T12:00:00Z" },
];

let fetchMock: ReturnType<typeof vi.fn>;

beforeEach(() => {
  vi.resetAllMocks();
  fetchMock = vi.fn().mockResolvedValue(Response.json(cases));
  vi.stubGlobal("fetch", fetchMock);
});

afterEach(() => vi.unstubAllGlobals());

it("loads the existing API and connects description search, status filters, sorting, and detail links", async () => {
  render(<CasesPage />);
  const user = userEvent.setup();

  expect(await screen.findByText("Connection drops during calls")).toBeInTheDocument();
  expect(fetchMock).toHaveBeenCalledWith("/api/cases", undefined);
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
  fetchMock.mockResolvedValue(Response.json([]));
  render(<CasesPage />);
  expect(await screen.findByText("No cases yet")).toBeInTheDocument();
  expect(screen.queryByRole("alert")).not.toBeInTheDocument();
});

it.each([
  ["HTTP failure", () => Promise.resolve(new Response("internal details", { status: 500 }))],
  ["network failure", () => Promise.reject(new Error("private internal address"))],
  ["invalid JSON", () => Promise.resolve(new Response("not JSON"))],
  ["invalid case data", () => Promise.resolve(Response.json([{ id: null }]))],
] as const)("shows a safe error for %s", async (_name, response) => {
  fetchMock.mockImplementation(response);
  render(<CasesPage />);
  expect(await screen.findByRole("alert")).toHaveTextContent("Could not load cases");
  expect(screen.queryByText("No cases yet")).not.toBeInTheDocument();
  expect(screen.getByRole("alert")).not.toHaveTextContent(/internal|private/);
});

const rankedCases = [
  { id: "case-3", title: "Database outage", description: "Checkout is failing", status: "open", priority: "critical", assigned_engineer: { id: "maya-chen", name: "Maya Chen" }, created_at: "2026-09-29T12:00:00Z" },
  { id: "case-4", title: "Printer jam", description: "Tray two is stuck", status: "open", priority: "low", assigned_engineer: null, created_at: "2026-09-26T12:00:00Z" },
];

it("shows each case's priority and assignee, or Unassigned when nobody owns it", async () => {
  fetchMock.mockResolvedValue(Response.json(rankedCases));
  render(<CasesPage />);

  const [outage, jam] = await screen.findAllByRole("article");
  expect(outage).toHaveTextContent("critical");
  expect(outage).toHaveTextContent("Assigned to Maya Chen");
  expect(jam).toHaveTextContent("low");
  expect(jam).toHaveTextContent("Unassigned");
});

it("filters by priority and combines with the status filter", async () => {
  fetchMock.mockResolvedValue(Response.json(rankedCases));
  render(<CasesPage />);
  const user = userEvent.setup();

  await screen.findAllByRole("article");
  await user.selectOptions(screen.getByLabelText("Priority"), "critical");
  expect(screen.getAllByRole("article")).toHaveLength(1);
  expect(screen.getByText("Database outage")).toBeInTheDocument();
  expect(screen.queryByText("Printer jam")).not.toBeInTheDocument();

  await user.click(screen.getByRole("tab", { name: /resolved/i }));
  expect(screen.getByText("No matching cases")).toBeInTheDocument();

  await user.click(screen.getByRole("button", { name: "Reset filters" }));
  expect(screen.getAllByRole("article")).toHaveLength(2);
});

it("filters the team queue to unassigned cases and keeps My cases unavailable until user-specific filtering exists", async () => {
  fetchMock.mockResolvedValue(Response.json(rankedCases));
  render(<CasesPage />);
  const user = userEvent.setup();

  expect(await screen.findByRole("tab", { name: "My cases" })).toBeDisabled();
  expect(await screen.findAllByRole("article")).toHaveLength(2);

  await user.click(screen.getByRole("tab", { name: /unassigned/i }));
  expect(screen.getAllByRole("article")).toHaveLength(1);
  expect(screen.getByText("Printer jam")).toBeInTheDocument();
  expect(screen.queryByText("Database outage")).not.toBeInTheDocument();

  await user.click(screen.getByRole("tab", { name: /team queue/i }));
  expect(screen.getAllByRole("article")).toHaveLength(2);
});
