import { AppShell } from "@/components/AppShell";
import "./globals.css";
import "./theme.css";

export const metadata = {
  title: "reTedAI",
  description: "AI-assisted case diagnosis and automation",
};

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return (
    <html lang="en">
      <body>
        <AppShell>{children}</AppShell>
      </body>
    </html>
  );
}
