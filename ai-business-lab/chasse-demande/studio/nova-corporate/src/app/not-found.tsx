import Link from "next/link";
import { ArrowUpRight } from "lucide-react";
import { navigation } from "@/content/site";

export const metadata = { title: "Page introuvable", robots: { index: false, follow: false } };

export default function Introuvable() {
  return (
    <section className="relative isolate flex min-h-svh flex-col justify-end overflow-hidden bg-ink text-paper">
      <div
        aria-hidden
        className="pointer-events-none absolute inset-0 -z-10 bg-[radial-gradient(55%_60%_at_80%_20%,rgba(165,138,98,0.2),transparent_70%)]"
      />
      <span aria-hidden className="display pointer-events-none absolute right-4 top-24 select-none text-[38vw] leading-none text-white/[0.04] md:right-10">
        404
      </span>
      <div className="relative mx-auto w-full max-w-[1400px] px-5 pb-16 pt-40 md:px-10 md:pb-24">
        <p className="eyebrow">Erreur 404</p>
        <h1 className="display mt-5 text-[13vw] md:text-[8.4vw] xl:text-[7.75rem]">
          Cette page <em>n’existe pas.</em>
        </h1>
        <p className="mt-8 max-w-xl text-base leading-relaxed text-paper/80 md:text-lg">
          L’adresse a peut-être changé, ou le lien contenait une erreur. Voici où aller ensuite.
        </p>
        <div className="mt-10 flex flex-wrap items-center gap-x-8 gap-y-4 border-t border-white/15 pt-7">
          <Link
            href="/"
            className="group inline-flex items-center gap-3 rounded-full bg-bronze px-7 py-3.5 text-[0.95rem] font-medium text-ink transition-colors duration-300 hover:bg-paper"
          >
            Retour à l’accueil
            <ArrowUpRight className="size-4" aria-hidden />
          </Link>
          {navigation.map((l) => (
            <Link key={l.href} href={l.href} className="fil py-2 text-sm text-paper/85">
              {l.label}
            </Link>
          ))}
        </div>
      </div>
    </section>
  );
}
