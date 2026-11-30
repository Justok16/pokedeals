import type { Metadata, Viewport } from "next";
import { Suspense } from "react";
import "./globals.css";
import { Header } from "@/components/site/header";
import { Footer } from "@/components/site/footer";
import { Rideau } from "@/components/site/rideau";
import { SmoothScroll } from "@/components/site/smooth-scroll";
import { INDEXABLE, URL_SITE, meta } from "@/lib/meta";

const TITRE = "NOVA CORPORATE : conseil, innovation et solutions professionnelles";
const DESCRIPTION =
  "Nova accompagne les directions qui veulent moins de projets et plus de résultats. Entreprise fictive : site de démonstration.";

export const metadata: Metadata = {
  ...meta({ titre: TITRE, description: DESCRIPTION, chemin: "/" }),
  metadataBase: new URL(URL_SITE),
  title: { default: TITRE, template: "%s | NOVA CORPORATE" },
  applicationName: "NOVA CORPORATE",
  // Entreprise fictive : pas d'indexation tant que NEXT_PUBLIC_INDEXABLE n'est pas "true".
  robots: INDEXABLE ? { index: true, follow: true } : { index: false, follow: false },
  formatDetection: { telephone: false, email: false, address: false },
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
          <Rideau />
        </Suspense>
        <main id="contenu" tabIndex={-1} className="flex-1 outline-none">
          {children}
        </main>
        <Footer />
      </body>
    </html>
  );
}
