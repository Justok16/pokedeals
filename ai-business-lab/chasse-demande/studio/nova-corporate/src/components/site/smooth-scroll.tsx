"use client";

import { useEffect } from "react";
import { usePathname } from "next/navigation";
import Lenis from "lenis";
import gsap from "gsap";
import { ScrollTrigger } from "gsap/ScrollTrigger";

gsap.registerPlugin(ScrollTrigger);

/**
 * Défilement lissé (Lenis) synchronisé avec GSAP ScrollTrigger, et animations d'apparition de tout le site.
 * - Les éléments [data-reveal] montent en fondu quand ils entrent à l'écran.
 * - Les titres .line-mask se dévoilent ligne par ligne.
 * Avec « animations réduites » : aucun lissage, tout est affiché d'emblée (géré aussi en CSS).
 */
export function SmoothScroll() {
  const pathname = usePathname();

  useEffect(() => {
    const reduit = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (reduit) return;

    const lenis = new Lenis({ duration: 1.1, smoothWheel: true });
    lenis.on("scroll", ScrollTrigger.update);
    const tick = (t: number) => lenis.raf(t * 1000);
    gsap.ticker.add(tick);
    gsap.ticker.lagSmoothing(0);

    return () => {
      gsap.ticker.remove(tick);
      lenis.destroy();
    };
  }, []);

  useEffect(() => {
    const reduit = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (reduit) return;

    const ctx = gsap.context(() => {
      gsap.utils.toArray<HTMLElement>("[data-reveal]").forEach((el) => {
        gsap.to(el, {
          opacity: 1,
          y: 0,
          duration: 1,
          ease: "power3.out",
          delay: Number(el.dataset.revealDelay ?? 0),
          scrollTrigger: { trigger: el, start: "top 97%", once: true },
        });
      });
      gsap.utils.toArray<HTMLElement>("[data-lines]").forEach((bloc) => {
        gsap.to(bloc.querySelectorAll(".line-mask > span"), {
          y: 0,
          duration: 1.2,
          ease: "power4.out",
          stagger: 0.09,
          delay: Number(bloc.dataset.linesDelay ?? 0),
          scrollTrigger: { trigger: bloc, start: "top 97%", once: true },
        });
      });
      // Parallaxe douce des visuels : l'image glisse un peu moins vite que la page.
      gsap.utils.toArray<HTMLElement>("[data-parallax]").forEach((el) => {
        gsap.fromTo(
          el,
          { yPercent: -5 },
          { yPercent: 5, ease: "none", scrollTrigger: { trigger: el.parentElement, start: "top bottom", end: "bottom top", scrub: true } },
        );
      });
      // Traits qui se tracent de gauche à droite à l'entrée d'un bloc.
      gsap.utils.toArray<HTMLElement>("[data-trait]").forEach((el) => {
        gsap.fromTo(
          el,
          { scaleX: 0 },
          { scaleX: 1, duration: 1.4, ease: "power3.inOut", transformOrigin: "left center", scrollTrigger: { trigger: el, start: "top 92%", once: true } },
        );
      });
    });
    // Nouvelle page : on arrive en haut, sauf si l'adresse vise une ancre (/services#innovation).
    const cible = window.location.hash ? document.getElementById(decodeURIComponent(window.location.hash.slice(1))) : null;
    if (cible) cible.scrollIntoView({ block: "start" });
    else window.scrollTo(0, 0);
    ScrollTrigger.refresh();
    return () => ctx.revert();
  }, [pathname]);

  return null;
}
