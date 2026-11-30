"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { useEffect, useState } from "react";
import { Menu, X } from "lucide-react";
import { navigation, site } from "@/content/site";
import { cn } from "@/lib/utils";

/** En-tête fixe : transparent sur le hero, fond noir fin dès que l'on défile. Menu plein écran sur téléphone. */
export function Header() {
  const pathname = usePathname();
  const [defile, setDefile] = useState(false);
  const [ouvert, setOuvert] = useState(false);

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

  useEffect(() => {
    if (!ouvert) return;
    const surTouche = (e: KeyboardEvent) => e.key === "Escape" && setOuvert(false);
    window.addEventListener("keydown", surTouche);
    return () => window.removeEventListener("keydown", surTouche);
  }, [ouvert]);

  return (
    <header
      className={cn(
        "fixed inset-x-0 top-0 z-50 text-paper transition-[background-color,border-color,padding] duration-500",
        defile || ouvert ? "border-b border-white/10 bg-ink/95 py-3 backdrop-blur-md" : "border-b border-transparent py-5",
      )}
    >
      <div className="mx-auto flex max-w-[1400px] items-center justify-between px-5 md:px-10">
        <Link href="/" className="flex items-center gap-3" aria-label={`${site.nom}, accueil`} onClick={() => setOuvert(false)}>
          <span aria-hidden className="block h-px w-7 bg-bronze" />
          <span className="text-[0.95rem] font-semibold tracking-[0.02em]">NOVA</span>
          <span className="hidden text-[0.95rem] font-light text-paper/70 sm:inline">Corporate</span>
        </Link>

        <nav aria-label="Navigation principale" className="hidden items-center gap-9 md:flex">
          {navigation.map((lien) => (
            <Link
              key={lien.href}
              href={lien.href}
              aria-current={pathname === lien.href ? "page" : undefined}
              className="fil text-sm text-paper/85 transition-colors hover:text-white"
            >
              {lien.label}
            </Link>
          ))}
          <Link
            href="/contact"
            className="rounded-full border border-bronze/70 px-5 py-2 text-sm text-paper transition-colors duration-300 hover:bg-bronze hover:text-ink"
          >
            Nous écrire
          </Link>
        </nav>

        <button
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
