"use client";

import { useEffect, useRef, useState } from "react";
import gsap from "gsap";
import { ScrollTrigger } from "gsap/ScrollTrigger";

gsap.registerPlugin(ScrollTrigger);

// Points de passage du fil, en fractions de la largeur et de la hauteur du conteneur.
const TRACE = [
  ["M", 0.97, 0],
  ["C", 0.97, 0.14, 0.6, 0.16, 0.52, 0.22],
  ["S", 0.02, 0.3, 0.02, 0.46],
  ["S", 0.4, 0.66, 0.7, 0.72],
  ["S", 0.98, 0.84, 0.98, 1],
] as const;

function chemin(l: number, h: number) {
  return TRACE.map(([cmd, ...v]) => `${cmd} ${v.map((n, i) => (i % 2 === 0 ? n * l : n * h).toFixed(1)).join(" ")}`).join(" ");
}

/**
 * Le fil de bronze : une ligne fine qui serpente derrière le contenu et se dessine au rythme du défilement.
 * À placer dans un conteneur `relative` ; le fil en occupe toute la hauteur.
 * Le tracé est calculé en pixels réels (et recalculé si la taille change), pour que sa longueur soit exacte.
 */
export function Thread({ className = "" }: { className?: string }) {
  const boite = useRef<HTMLDivElement>(null);
  const trait = useRef<SVGPathElement>(null);
  const [taille, setTaille] = useState<{ l: number; h: number } | null>(null);

  useEffect(() => {
    const el = boite.current;
    if (!el) return;
    const observateur = new ResizeObserver(([entree]) => {
      const { width, height } = entree.contentRect;
      setTaille({ l: Math.round(width), h: Math.round(height) });
    });
    observateur.observe(el);
    return () => observateur.disconnect();
  }, []);

  useEffect(() => {
    const el = trait.current;
    if (!el || !taille) return;
    if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    const longueur = el.getTotalLength();
    gsap.set(el, { strokeDasharray: longueur, strokeDashoffset: longueur });
    const anim = gsap.to(el, {
      strokeDashoffset: 0,
      ease: "none",
      scrollTrigger: { trigger: boite.current, start: "top 75%", end: "bottom 60%", scrub: 0.6 },
    });
    return () => {
      anim.scrollTrigger?.kill();
      anim.kill();
    };
  }, [taille]);

  return (
    <div ref={boite} aria-hidden className={`pointer-events-none absolute inset-0 overflow-hidden ${className}`}>
      {taille && (
        <svg width={taille.l} height={taille.h} viewBox={`0 0 ${taille.l} ${taille.h}`} className="block">
          <path ref={trait} d={chemin(taille.l, taille.h)} fill="none" stroke="#a58a62" strokeWidth="1" opacity="0.5" />
        </svg>
      )}
    </div>
  );
}
