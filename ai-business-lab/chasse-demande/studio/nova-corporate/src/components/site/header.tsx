"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { useEffect, useRef, useState } from "react";
import { Menu, X } from "lucide-react";
import { navigation, site } from "@/content/site";
import { cn } from "@/lib/utils";

/** En-tête fixe : transparent sur le hero, fond noir fin dès que l'on défile. Menu plein écran sur téléphone. */
export function Header() {
  const pathname = usePathname();
  const [defile, setDefile] = useState(false);
  const [ouvert, setOuvert] = useState(false);
  const entete = useRef<HTMLElement>(null);
  const bouton = useRef<HTMLButtonElement>(null);
  const rendreFocus = useRef(false);

  useEffect(() => {
    const surDefilement = () => setDefile(window.scrollY > 24);
    surDefilement();
    window.addEventListener("scroll", surDefilement, { passive: true });
    return () => window.removeEventListener("scroll", surDefilement);
  }, []);

  useEffect(() => {
    document.documentElement.style.overflow = ouvert ? "hidden" : "";
    return () => {
      document.documentElement.style.overflow = "";
    };
  }, [ouvert]);

  // Menu ouvert : le focus entre dans le menu, y reste (Tab tourne en boucle), Échap ferme et rend le focus au bouton.
  useEffect(() => {
    if (!ouvert) return;
    const zone = entete.current;
    const declencheur = bouton.current;
    const focusables = () => Array.from(zone?.querySelectorAll<HTMLElement>("a[href], button") ?? []).filter((el) => el.offsetParent !== null);
    zone?.querySelector<HTMLElement>("#menu-mobile a")?.focus();
    const surTouche = (e: KeyboardEvent) => {
      if (e.key === "Escape") {
        rendreFocus.current = true;
        setOuvert(false);
        return;
      }
      if (e.key !== "Tab") return;
      const liste = focusables();
      if (liste.length === 0) return;
      const premier = liste[0];
      const dernier = liste[liste.length - 1];
      const actif = document.activeElement as HTMLElement | null;
      if (!actif || !zone?.contains(actif)) {
        e.preventDefault();
        premier.focus();
      } else if (e.shiftKey && actif === premier) {
        e.preventDefault();
        dernier.focus();
      } else if (!e.shiftKey && actif === dernier) {
        e.preventDefault();
        premier.focus();
      }
    };
    window.addEventListener("keydown", surTouche);
    return () => {
      window.removeEventListener("keydown", surTouche);
      // Fermeture par Échap : le focus revient au bouton du menu (après un clic sur un lien, la page change).
      if (rendreFocus.current) declencheur?.focus();
      rendreFocus.current = false;
    };
  }, [ouvert]);

  // Passage en grand écran : le menu téléphone se referme de lui-même.
  useEffect(() => {
    const large = window.matchMedia("(min-width: 768px)");
    const surChangement = () => large.matches && setOuvert(false);
    large.addEventListener("change", surChangement);
    return () => large.removeEventListener("change", surChangement);
  }, []);

  return (
    <header
      ref={entete}
      className={cn(
        "fixed inset-x-0 top-0 z-50 text-paper transition-[background-color,border-color,padding] duration-500",
        defile || ouvert ? "border-b border-white/10 bg-ink/95 py-3 backdrop-blur-md" : "border-b border-transparent py-5",
      )}
    >
      <div className="mx-auto flex max-w-[1400px] items-center justify-between px-5 md:px-10">
        <Link href="/" className="flex items-center gap-3" onClick={() => setOuvert(false)}>
          <span aria-hidden className="block h-px w-7 bg-bronze" />
          <span className="text-[0.95rem] font-semibold tracking-[0.02em]">NOVA</span>
          <span className="hidden text-[0.95rem] font-light text-paper/70 sm:inline">Corporate</span>
          <span className="sr-only">, retour à l’accueil</span>
        </Link>

        <nav aria-label="Navigation principale" className="hidden items-center gap-9 md:flex">
          {navigation.map((lien) => (
            <Link
              key={lien.href}
              href={lien.href}
              aria-current={pathname === lien.href ? "page" : undefined}
              className="fil py-2 text-sm text-paper/85 transition-colors hover:text-white aria-[current=page]:text-white"
            >
              {lien.label}
            </Link>
          ))}
          <Link
            href="/contact"
            aria-current={pathname === "/contact" ? "page" : undefined}
            className="rounded-full border border-bronze/70 px-5 py-2 text-sm text-paper transition-colors duration-300 hover:bg-bronze hover:text-ink aria-[current=page]:bg-bronze aria-[current=page]:text-ink"
          >
            Nous écrire
          </Link>
        </nav>

        <button
          ref={bouton}
          type="button"
          className="-mr-2 flex size-11 items-center justify-center md:hidden"
          aria-expanded={ouvert}
          aria-controls="menu-mobile"
          aria-label={ouvert ? "Fermer le menu" : "Ouvrir le menu"}
          onClick={() => setOuvert((v) => !v)}
        >
          {ouvert ? <X className="size-6" /> : <Menu className="size-6" />}
        </button>
      </div>

      <div
        id="menu-mobile"
        hidden={!ouvert}
        className="fixed inset-x-0 bottom-0 top-[61px] overflow-y-auto bg-ink px-5 pb-10 pt-8 md:hidden"
      >
        <nav aria-label="Navigation mobile" className="flex flex-col">
          {[...navigation, { href: "/contact", label: "Contact" }].map((lien) => (
            <Link
              key={lien.href}
              href={lien.href}
              onClick={() => setOuvert(false)}
              aria-current={pathname === lien.href ? "page" : undefined}
              className="display border-b border-white/10 py-5 text-[2.6rem] text-paper aria-[current=page]:text-bronze-light"
            >
              {lien.label}
            </Link>
          ))}
        </nav>
        <p className="mt-8 text-sm text-paper/60">{site.mention}</p>
      </div>
    </header>
  );
}
