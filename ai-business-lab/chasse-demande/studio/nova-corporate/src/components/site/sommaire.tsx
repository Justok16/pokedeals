"use client";

import { useEffect, useState } from "react";

/** Sommaire qui suit la lecture : le lien du bloc affiché à l'écran est souligné. */
export function Sommaire({ titre, entrees }: { titre: string; entrees: readonly { slug: string; titre: string }[] }) {
  const [actif, setActif] = useState<string>(entrees[0]?.slug ?? "");

  useEffect(() => {
    const blocs = entrees.map((e) => document.getElementById(e.slug)).filter((b): b is HTMLElement => b !== null);
    const observateur = new IntersectionObserver(
      (vus) => {
        const visible = vus.filter((v) => v.isIntersecting).sort((a, b) => a.boundingClientRect.top - b.boundingClientRect.top)[0];
        if (visible) setActif(visible.target.id);
      },
      { rootMargin: "-25% 0px -55% 0px" },
    );
    blocs.forEach((b) => observateur.observe(b));
    return () => observateur.disconnect();
  }, [entrees]);

  return (
    <nav aria-label={titre} className="hidden md:block">
      <ul className="sticky top-32 space-y-4 text-sm">
        {entrees.map((e, i) => (
          <li key={e.slug}>
            <a
              href={`#${e.slug}`}
              aria-current={actif === e.slug ? "location" : undefined}
              className="fil inline-flex gap-3 py-1 text-ink/70 transition-colors hover:text-ink aria-[current=location]:text-ink"
            >
              <span className="tabular-nums text-ink/50">0{i + 1}</span>
              {e.titre}
            </a>
          </li>
        ))}
      </ul>
    </nav>
  );
}
