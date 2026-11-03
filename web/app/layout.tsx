import { AuthProvider } from "@/components/AuthProvider";
import { AuthBoundary } from "@/components/AuthBoundary";
import "./globals.css";
import "./theme.css";

export const metadata = {
  title: "reTedAI",
  description: "AI-assisted case diagnosis and automation",
};

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return (
    <html lang="en">
      <AuthProvider>
        <AuthProvider>{children}</AuthProvider>
      </AuthProvider>
    </html>
  );
}
