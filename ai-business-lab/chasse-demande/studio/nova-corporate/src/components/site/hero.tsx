"use client";

import dynamic from "next/dynamic";
import Link from "next/link";
import { useEffect, useState } from "react";
import { ArrowDown, ArrowUpRight } from "lucide-react";

const RibbonScene = dynamic(() => import("@/components/three/ribbon-scene"), { ssr: false });

/** Ruban dessiné en SVG : affiché tant que la 3D n'est pas prête, et à sa place si elle est désactivée. */
function RubanFixe() {
  return (
    <svg viewBox="0 0 1200 600" className="h-full w-full" preserveAspectRatio="xMidYMid meet" aria-hidden>
      <defs>
        <linearGradient id="bronze" x1="0" x2="1" y1="0" y2="1">
          <stop offset="0" stopColor="#e6cfa6" />
          <stop offset="0.45" stopColor="#a58a62" />
          <stop offset="1" stopColor="#4a3a24" />
        </linearGradient>
      </defs>
      <path
        d="M120 330 C 300 80, 520 120, 600 300 S 900 540, 1080 270"
        fill="none"
        stroke="url(#bronze)"
        strokeWidth="46"
        strokeLinecap="round"
        opacity="0.9"
      />
      <path d="M120 330 C 300 80, 520 120, 600 300 S 900 540, 1080 270" fill="none" stroke="#f3e2c2" strokeWidth="1.5" opacity="0.55" />
    </svg>
  );
}

/** La 3D n'est montée que si l'appareil sait l'afficher et si le visiteur n'a pas demandé moins d'animations. */
function use3D() {
  const [actif, setActif] = useState(false);
  useEffect(() => {
    const reduit = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    const economie = (navigator as Navigator & { connection?: { saveData?: boolean } }).connection?.saveData === true;
    let webgl = false;
    try {
      const c = document.createElement("canvas");
      webgl = Boolean(c.getContext("webgl2") || c.getContext("webgl"));
    } catch {
      webgl = false;
    }
    // Décision prise une seule fois, après le premier affichage : elle dépend du navigateur du visiteur.
    // eslint-disable-next-line react-hooks/set-state-in-effect
    setActif(webgl && !reduit && !economie);
  }, []);
  return actif;
}

export function Hero() {
  const avec3D = use3D();

  return (
    <section className="relative isolate flex min-h-svh flex-col justify-end overflow-hidden bg-ink text-paper">
      {/* Lueur chaude derrière le ruban, pour la profondeur */}
      <div
        aria-hidden
        className="pointer-events-none absolute inset-0 -z-10 bg-[radial-gradient(60%_55%_at_62%_38%,rgba(165,138,98,0.22),transparent_70%)]"
      />
      <div className="absolute inset-x-0 top-[8svh] -z-10 h-[62svh] md:left-[18%] md:top-[6svh] md:h-[78svh]">
        {avec3D ? <RibbonScene /> : <RubanFixe />}
      </div>

      <div className="mx-auto w-full max-w-[1400px] px-5 pb-10 pt-40 md:px-10 md:pb-14">
        <p className="eyebrow" data-reveal>
          Conseil, innovation et solutions professionnelles
        </p>
        <h1 className="display mt-5 text-[15.5vw] md:text-[10.2vw] xl:text-[9.4rem]" data-lines>
          <span className="line-mask">
            <span>Décider juste,</span>
          </span>
          <span className="line-mask">
            <span>
              avancer <em>net.</em>
            </span>
          </span>
        </h1>

        <div className="mt-10 grid gap-8 border-t border-white/15 pt-7 md:grid-cols-[1fr_auto] md:items-end">
          <p className="max-w-xl text-base leading-relaxed text-paper/80 md:text-lg" data-reveal data-reveal-delay="0.35">
            Nova accompagne les directions qui veulent moins de projets et plus de résultats : une stratégie claire,
            des produits testés, des équipes qui savent où elles vont.
          </p>
          <div className="flex flex-wrap items-center gap-x-8 gap-y-4" data-reveal data-reveal-delay="0.5">
            <Link
              href="/contact"
              className="group inline-flex items-center gap-3 rounded-full bg-bronze px-7 py-3.5 text-[0.95rem] font-medium text-ink transition-colors duration-300 hover:bg-paper"
            >
              Parler de votre projet
              <ArrowUpRight className="size-4 transition-transform duration-300 group-hover:-translate-y-0.5 group-hover:translate-x-0.5" />
            </Link>
            <a href="#maison" className="fil inline-flex items-center gap-2 text-sm text-paper/85">
              Découvrir <ArrowDown className="size-4" />
            </a>
          </div>
        </div>
      </div>
    </section>
  );
}
