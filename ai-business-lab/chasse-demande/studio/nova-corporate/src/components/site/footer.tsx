import Link from "next/link";
import { navigation, site } from "@/content/site";

/** Pied de page : la signature géante, soulignée par le fil de bronze. */
export function Footer() {
  return (
    <footer className="bg-ink text-paper">
      <div className="mx-auto max-w-[1400px] px-5 pb-10 pt-20 md:px-10 md:pt-28">
        <div className="grid gap-12 md:grid-cols-[1.4fr_1fr_1fr]">
          <div>
            <p className="display text-4xl md:text-5xl">
              Une question, <em>un projet</em> ?
            </p>
            <Link href="/contact" className="fil mt-6 inline-block py-1 text-base text-bronze-light">
              Écrivez-nous
            </Link>
          </div>
          <nav aria-label="Plan du site" className="flex flex-col gap-3 text-sm text-paper/80">
            {navigation.map((l) => (
              <Link key={l.href} href={l.href} className="fil w-fit py-1 hover:text-white">
                {l.label}
              </Link>
            ))}
            <Link href="/contact" className="fil w-fit py-1 hover:text-white">
              Contact
            </Link>
          </nav>
          <div className="text-sm leading-relaxed text-paper/70">
            <p className="text-paper">Coordonnées de démonstration</p>
            <p>12 rue de l’Exemple, 75000 Paris</p>
            <p>contact@nova-corporate.example</p>
            <p>01 00 00 00 00</p>
          </div>
        </div>

        <p aria-hidden className="display mt-20 select-none text-[19vw] leading-[0.8] text-paper/95 md:mt-28 md:text-[15.5vw]">
          Nova
        </p>
        <span aria-hidden className="mt-4 block h-px w-full bg-bronze" />
        <div className="mt-5 flex flex-col justify-between gap-2 text-xs text-paper/60 sm:flex-row">
          <p>© {site.nom}. {site.mention}</p>
          <p>Aucun témoignage ni client réel n’est présenté sur ce site.</p>
        </div>
      </div>
    </footer>
  );
}
