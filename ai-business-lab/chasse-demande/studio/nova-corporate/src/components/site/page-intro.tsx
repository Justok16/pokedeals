import type { ReactNode } from "react";

/** En-tête des pages intérieures : surtitre, grand titre dévoilé ligne par ligne, phrase d'introduction. */
export function PageIntro({ surtitre, lignes, intro }: { surtitre: string; lignes: ReactNode[]; intro: string }) {
  return (
    <section className="relative isolate overflow-hidden bg-ink text-paper">
      <div
        aria-hidden
        className="pointer-events-none absolute inset-0 -z-10 bg-[radial-gradient(55%_70%_at_85%_10%,rgba(165,138,98,0.2),transparent_70%)]"
      />
      <div className="mx-auto max-w-[1400px] px-5 pb-16 pt-40 md:px-10 md:pb-24 md:pt-56">
        <p className="eyebrow" data-reveal>
          {surtitre}
        </p>
        <h1 className="display mt-5 text-[13vw] md:text-[8.4vw] xl:text-[7.75rem]" data-lines>
          {lignes.map((ligne, i) => (
            <span key={i} className="line-mask">
              <span>{ligne}</span>
            </span>
          ))}
        </h1>
        <span aria-hidden data-trait className="mt-10 block h-px max-w-2xl bg-white/20" />
        <p
          className="max-w-2xl pt-7 text-base leading-relaxed text-paper/80 md:text-lg"
          data-reveal
          data-reveal-delay="0.3"
        >
          {intro}
        </p>
      </div>
    </section>
  );
}
