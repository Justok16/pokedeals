import Link from "next/link";
import { ArrowUpRight } from "lucide-react";

/** Bandeau d'appel à l'action, en bas de chaque page. */
export function Appel({ lignes = ["Parlons de ce", "qui vous occupe."] }: { lignes?: string[] }) {
  return (
    <section className="relative overflow-hidden bg-bronze text-ink">
      <div className="mx-auto max-w-[1400px] px-5 py-24 md:px-10 md:py-36">
        <h2 className="display text-[13vw] md:text-[8.5vw] xl:text-[8rem]" data-lines>
          {lignes.map((ligne) => (
            <span key={ligne} className="line-mask">
              <span>{ligne}</span>
            </span>
          ))}
        </h2>
        <div className="mt-10 flex flex-wrap items-center gap-6" data-reveal>
          <Link
            href="/contact"
            className="group inline-flex items-center gap-3 rounded-full bg-ink px-8 py-4 text-paper transition-colors duration-300 hover:bg-paper hover:text-ink"
          >
            Prendre contact
            <ArrowUpRight className="size-4 transition-transform duration-300 group-hover:-translate-y-0.5 group-hover:translate-x-0.5" />
          </Link>
          <p className="max-w-sm text-[0.95rem] font-medium leading-relaxed text-ink">
            Un premier échange de trente minutes, sans engagement, pour voir si nous pouvons vous être utiles.
          </p>
        </div>
      </div>
    </section>
  );
}
