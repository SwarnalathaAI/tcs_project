import "./globals.css";
import type { Metadata } from "next";
import { SessionProvider } from "next-auth/react";
import ClientShell from "./components/ClientShell";
import ConditionalShell from "./components/ConditionalShell";
import { APP_NAME, APP_TAGLINE } from "@/lib/branding";

export const metadata: Metadata = {
  title: APP_NAME,
  description: APP_TAGLINE,
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {

  return (
    <html lang="en" className="h-full" suppressHydrationWarning>
      <head>
        <script src="/env-config.js" />
      </head>
      <body className="antialiased h-full">
        <SessionProvider refetchOnWindowFocus={true}>
          <ConditionalShell>{children}</ConditionalShell>
        </SessionProvider>
      </body>
    </html>
  );
}
