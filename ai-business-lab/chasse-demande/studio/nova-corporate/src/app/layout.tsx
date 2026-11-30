import type { Metadata, Viewport } from "next";
import { Suspense } from "react";
import "./globals.css";
import { Header } from "@/components/site/header";
import { Footer } from "@/components/site/footer";
import { SmoothScroll } from "@/components/site/smooth-scroll";

export const metadata: Metadata = {
  title: { default: "NOVA CORPORATE : conseil, innovation et solutions professionnelles", template: "%s | NOVA CORPORATE" },
  description:
    "Nova accompagne les directions qui veulent moins de projets et plus de résultats. Entreprise fictive : site de démonstration.",
  robots: { index: false, follow: false },
};

export const viewport: Viewport = { themeColor: "#101010" };

// Active les états de départ des animations seulement si JavaScript tourne : sans lui, tout le contenu reste visible.
const amorce = "document.documentElement.classList.add('js-anim')";

export default function RootLayout({ children }: LayoutProps<"/">) {
  return (
    <html lang="fr" className="antialiased" suppressHydrationWarning>
      <head>
        <script dangerouslySetInnerHTML={{ __html: amorce }} />
      </head>
      <body className="flex min-h-svh flex-col">
        <a href="#contenu" className="sr-only focus:not-sr-only focus:fixed focus:left-4 focus:top-4 focus:z-[60] focus:rounded focus:bg-paper focus:px-4 focus:py-2 focus:text-ink">
          Aller au contenu
        </a>
        <Suspense fallback={null}>
          <Header />
          <SmoothScroll />
        </Suspense>
        <main id="contenu" className="flex-1">
          {children}
        </main>
        <Footer />
      </body>
    </html>
  );
}
