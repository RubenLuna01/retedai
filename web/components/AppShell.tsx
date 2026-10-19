"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import type { ReactNode } from "react";

const navigation = [
  { href: "/", label: "Cases", icon: "grid" },
  { href: "/cases/new", label: "New case", icon: "plus" },
  { href: "/knowledge", label: "Knowledge Base", icon: "book" },
] as const;

function pageHeading(pathname: string) {
  if (pathname === "/knowledge") {
    return {
      title: "Knowledge Base",
      subtitle: "Search runbooks and previous support cases",
    };
  }
  if (pathname === "/cases/new") {
    return {
      title: "New case",
      subtitle: "Capture an issue for the support team",
    };
  }
  if (pathname.startsWith("/cases/")) {
    return {
      title: "Case details",
      subtitle: "Review, assign, and investigate this support case",
    };
  }
  return {
    title: "Cases",
    subtitle: "Queue, assignment, and approvals for the support team",
  };
}

function NavIcon({ name }: { name: (typeof navigation)[number]["icon"] }) {
  if (name === "plus") {
    return <span className="navIcon navIconPlus" aria-hidden="true">+</span>;
  }
  if (name === "book") {
    return <span className="navIcon navIconBook" aria-hidden="true">▤</span>;
  }
  return <span className="navIcon navIconGrid" aria-hidden="true"><i /><i /><i /><i /></span>;
}

export function AppShell({ children }: { children: ReactNode }) {
  const pathname = usePathname();
  const heading = pageHeading(pathname);

  return (
    <div className="appShell">
      <aside className="sidebar">
        <Link className="brandBlock" href="/" aria-label="Retedai IT Support Platform home">
          <span className="brandMark" aria-hidden="true"><i /><i /><i /></span>
          <span className="brandName">Retedai</span>
          <span className="brandCaption">IT SUPPORT PLATFORM</span>
        </Link>

        <nav className="primaryNav" aria-label="Primary navigation">
          <p className="navSectionLabel">Workspace</p>
          {navigation.map((item) => {
            const active = item.href === "/"
              ? pathname === "/" || (pathname.startsWith("/cases/") && pathname !== "/cases/new")
              : pathname === item.href;
            return (
              <Link
                aria-current={active ? "page" : undefined}
                className={active ? "navLink active" : "navLink"}
                href={item.href}
                key={item.href}
              >
                <NavIcon name={item.icon} />
                <span>{item.label}</span>
              </Link>
            );
          })}
          <p className="navSectionLabel navSectionLabelPlatform">Platform</p>
          <span className="navLink navLinkUnavailable" aria-disabled="true" title="Not available yet">
            <span className="navIcon" aria-hidden="true">♧</span>
            <span>Team &amp; Routing</span>
            <span className="comingSoon">Soon</span>
          </span>
          <span className="navLink navLinkUnavailable" aria-disabled="true" title="Not available yet">
            <span className="navIcon" aria-hidden="true">⌁</span>
            <span>Automation Log</span>
            <span className="comingSoon">Soon</span>
          </span>
          <span className="navLink navLinkUnavailable" aria-disabled="true" title="Not available yet">
            <span className="navIcon" aria-hidden="true">⌁</span>
            <span>Platform Health</span>
            <span className="comingSoon">Soon</span>
          </span>
          <span className="navLink navLinkUnavailable" aria-disabled="true" title="Not available yet">
            <span className="navIcon" aria-hidden="true">♧</span>
            <span>Notifications</span>
            <span className="comingSoon">Soon</span>
          </span>
        </nav>

        <div className="sidebarFooter">
          <span className="workspaceAvatar" aria-hidden="true">R</span>
          <span><strong>Support workspace</strong><small>IT support team</small></span>
        </div>
      </aside>

      <div className="appMain">
        <header className="topBar">
          <div>
            <p className="topBarEyebrow">Retedai workspace</p>
            <h1>{heading.title}</h1>
            <p className="topBarSubtitle">{heading.subtitle}</p>
          </div>
          <div className="topBarActions">
            <span className="topBarBadge" aria-label="Retedai workspace">R</span>
          </div>
        </header>
        <main>{children}</main>
      </div>
    </div>
  );
}
