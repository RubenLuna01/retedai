import { fireEvent, render, screen, waitFor } from "@testing-library/react";
import { beforeEach, expect, it, vi } from "vitest";

import { AuthBoundary } from "../components/AuthBoundary";
import { AuthProvider } from "../components/AuthProvider";
import LoginPage from "../app/login/page";

const { auth, navigation } = vi.hoisted(() => ({
  auth: {
    initializeKeycloak: vi.fn(),
    beginLogin: vi.fn(),
    beginLogout: vi.fn(),
    getUserName: vi.fn(),
  },
  navigation: {
    pathname: "/cases/123",
    replace: vi.fn(),
  },
}));

vi.mock("../lib/keycloak", () => auth);
vi.mock("next/navigation", () => ({
  usePathname: () => navigation.pathname,
  useRouter: () => ({ replace: navigation.replace }),
}));

beforeEach(() => {
  vi.resetAllMocks();
  auth.initializeKeycloak.mockResolvedValue(false);
  navigation.pathname = "/cases/123";
});

it("redirects anonymous users to login without rendering protected content", async () => {
  render(
    <AuthProvider>
      <AuthBoundary><p>Protected case data</p></AuthBoundary>
    </AuthProvider>,
  );

  await waitFor(() => {
    expect(navigation.replace).toHaveBeenCalledWith("/login?returnTo=%2Fcases%2F123");
  });
  expect(screen.queryByText("Protected case data")).not.toBeInTheDocument();
});

it("starts Keycloak login from the login screen", async () => {
  navigation.pathname = "/login";
  render(
    <AuthProvider>
      <AuthBoundary><LoginPage /></AuthBoundary>
    </AuthProvider>,
  );

  fireEvent.click(await screen.findByRole("button", { name: /continue with keycloak/i }));

  expect(auth.beginLogin).toHaveBeenCalledOnce();
});

it("returns authenticated users from login to a safe requested path", async () => {
  auth.initializeKeycloak.mockResolvedValue(true);
  navigation.pathname = "/login";
  window.history.replaceState({}, "", "/login?returnTo=%2Fcases%2F123");
  render(
    <AuthProvider>
      <AuthBoundary><LoginPage /></AuthBoundary>
    </AuthProvider>,
  );

  await waitFor(() => expect(navigation.replace).toHaveBeenCalledWith("/cases/123"));
});

it("starts Keycloak logout from the authenticated workspace", async () => {
  auth.initializeKeycloak.mockResolvedValue(true);
  auth.getUserName.mockReturnValue("Test Analyst");
  render(
    <AuthProvider>
      <AuthBoundary><p>Protected case data</p></AuthBoundary>
    </AuthProvider>,
  );

  fireEvent.click(await screen.findByRole("button", { name: /sign out/i }));

  expect(auth.beginLogout).toHaveBeenCalledOnce();
});
