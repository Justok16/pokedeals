"use client";

import { useEffect, useRef } from "react";
import gsap from "gsap";
import { ScrollTrigger } from "gsap/ScrollTrigger";

gsap.registerPlugin(ScrollTrigger);

/**
 * Le fil de bronze : une ligne fine qui serpente derrière le contenu et se dessine au rythme du défilement.
 * À placer dans un conteneur `relative` ; le fil en occupe toute la hauteur.
 */
export function Thread({ className = "" }: { className?: string }) {
  const chemin = useRef<SVGPathElement>(null);

  useEffect(() => {
    const el = chemin.current;
    if (!el) return;
    if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    // pathLength="1" sur le tracé : le pointillé se règle de 0 à 1, quelle que soit la taille réelle à l'écran.
    gsap.set(el, { strokeDasharray: 1, strokeDashoffset: 1 });
    const anim = gsap.to(el, {
      strokeDashoffset: 0,
      ease: "none",
      scrollTrigger: { trigger: el.ownerSVGElement?.parentElement, start: "top 75%", end: "bottom 60%", scrub: 0.6 },
    });
    return () => {
      anim.scrollTrigger?.kill();
      anim.kill();
    };
  }, []);

  return (
    <div aria-hidden className={`pointer-events-none absolute inset-0 overflow-hidden ${className}`}>
      <svg className="h-full w-full" viewBox="0 0 100 100" preserveAspectRatio="none">
        <path
          ref={chemin}
          pathLength={1}
          d="M 97 0 C 97 14, 60 16, 52 22 S 2 30, 2 46 S 40 66, 70 72 S 98 84, 98 100"
          fill="none"
          stroke="#a58a62"
          strokeWidth="1"
          vectorEffect="non-scaling-stroke"
          opacity="0.5"
        />
      </svg>
    </div>
  );
}
