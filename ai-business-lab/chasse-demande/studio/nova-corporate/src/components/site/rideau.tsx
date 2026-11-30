"use client";

import { useEffect, useRef } from "react";
import { usePathname, useRouter } from "next/navigation";
import gsap from "gsap";

/**
 * Transition entre les pages : un rideau noir monte, la page change dessous, puis le rideau s'efface vers le haut.
 * - Seuls les liens internes vers une AUTRE page sont concernés (pas les ancres, ni les ouvertures dans un nouvel onglet).
 * - Avec « animations réduites », rien n'est intercepté : la navigation reste immédiate.
 * - Sécurité : si la page n'a pas changé après 4 secondes, le rideau se retire tout seul.
 */
export function Rideau() {
  const pathname = usePathname();
  const router = useRouter();
  const rideau = useRef<HTMLDivElement>(null);
  const couvert = useRef(false);
  const montee = useRef(false);
  const destination = useRef("/");
  const secours = useRef<ReturnType<typeof setTimeout> | null>(null);

  useEffect(() => {
    if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;

    const decouvrir = () => {
      if (secours.current) clearTimeout(secours.current);
      gsap.to(rideau.current, {
        yPercent: -100,
        duration: 0.7,
        ease: "power3.inOut",
        onComplete: () => {
          gsap.set(rideau.current, { yPercent: 100 });
          couvert.current = false;
        },
      });
    };

    const surClic = (e: MouseEvent) => {
      if (e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
      const lien = (e.target as Element | null)?.closest?.("a[href]") as HTMLAnchorElement | null;
      if (!lien || lien.target === "_blank" || lien.hasAttribute("download")) return;
      const cible = new URL(lien.href, window.location.href);
      if (cible.origin !== window.location.origin || cible.pathname === window.location.pathname) return;
      // Rideau en train de se retirer : le clic n'est pas retenu, la navigation se fait directement.
      if (couvert.current && !montee.current) return;
      e.preventDefault();
      destination.current = cible.pathname + cible.search + cible.hash;
      // Rideau en train de monter : seul le dernier lien cliqué compte.
      if (montee.current) return;
      couvert.current = true;
      montee.current = true;
      gsap.fromTo(
        rideau.current,
        { yPercent: 100 },
        {
          yPercent: 0,
          duration: 0.5,
          ease: "power3.inOut",
          onComplete: () => {
            montee.current = false;
            router.push(destination.current);
            secours.current = setTimeout(decouvrir, 4000);
          },
        },
      );
    };

    // Phase de capture : le clic est pris avant le lien de Next.js, qui laisse alors la main.
    document.addEventListener("click", surClic, true);
    return () => {
      document.removeEventListener("click", surClic, true);
      if (secours.current) clearTimeout(secours.current);
    };
  }, [router]);

  // La nouvelle page est en place : le rideau se retire.
  useEffect(() => {
    if (!couvert.current) return;
    if (secours.current) clearTimeout(secours.current);
    const anim = gsap.to(rideau.current, {
      yPercent: -100,
      duration: 0.7,
      delay: 0.12,
      ease: "power3.inOut",
      onComplete: () => {
        gsap.set(rideau.current, { yPercent: 100 });
        couvert.current = false;
      },
    });
    return () => {
      anim.kill();
    };
  }, [pathname]);

  return (
    <div
      ref={rideau}
      aria-hidden
      data-rideau
      className="pointer-events-none fixed inset-0 z-[70] bg-ink"
      style={{ transform: "translateY(100%)" }}
    >
      <span className="absolute inset-x-0 top-0 block h-px bg-bronze" />
      <span className="absolute inset-x-0 bottom-0 block h-px bg-bronze" />
    </div>
  );
}
