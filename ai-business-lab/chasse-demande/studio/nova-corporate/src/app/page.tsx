import Link from "next/link";
import { ArrowUpRight } from "lucide-react";
import { Hero } from "@/components/site/hero";
import { Thread } from "@/components/site/thread";
import { EtudeVisuel } from "@/components/site/etude-visuel";
import { expertises, realisations, services, valeurs } from "@/content/site";

export default function Accueil() {
  return (
    <>
      <Hero />

      {/* La maison : le manifeste */}
      <section id="maison" className="on-paper relative bg-paper">
        <Thread />
        <div className="relative mx-auto max-w-[1400px] px-5 py-24 md:px-10 md:py-40">
          <p className="eyebrow" data-reveal>
            La maison
          </p>
          <h2 className="display mt-6 max-w-5xl text-[2.7rem] md:text-7xl xl:text-[5.6rem]" data-lines>
            <span className="line-mask">
              <span>Un cabinet à taille humaine,</span>
            </span>
            <span className="line-mask">
              <span>
                pour des décisions <em>qui tiennent.</em>
              </span>
            </span>
          </h2>
          <div className="mt-14 grid gap-10 md:mt-20 md:grid-cols-2 md:gap-20">
            <p className="text-lg leading-relaxed md:text-xl" data-reveal>
              Nova réunit des consultants qui ont dirigé des équipes avant de conseiller. Nous intervenons là où une
              direction doit trancher : une gamme à relancer, une organisation à simplifier, un outil à choisir.
            </p>
            <div data-reveal data-reveal-delay="0.12">
              <p className="leading-relaxed text-ink/75">
                Notre méthode tient en trois temps. Écouter sur le terrain, proposer peu de choses et les mesurer,
                puis transmettre pour que vos équipes continuent seules. Nous préférons une mission courte et utile à
                une présence longue et confortable.
              </p>
              <Link href="/a-propos" className="fil mt-7 inline-flex items-center gap-2 text-[0.95rem] font-medium">
                Notre histoire <ArrowUpRight className="size-4" />
              </Link>
            </div>
          </div>
        </div>
      </section>

      {/* Services */}
      <section className="on-paper bg-paper">
        <div className="mx-auto max-w-[1400px] px-5 pb-24 md:px-10 md:pb-40">
          <div className="flex items-end justify-between gap-6 border-b border-ink/15 pb-8">
            <h2 className="display text-5xl md:text-7xl" data-lines>
              <span className="line-mask">
                <span>Services</span>
              </span>
            </h2>
            <Link href="/services" className="fil mb-2 hidden text-sm font-medium sm:inline-block">
              Tous les services
            </Link>
          </div>
          <ul>
            {services.map((s) => (
              <li key={s.slug} data-reveal>
                <Link
                  href={`/services#${s.slug}`}
                  className="group grid gap-4 border-b border-ink/15 py-8 transition-colors duration-500 hover:bg-ink hover:text-paper md:grid-cols-[1.1fr_1.3fr_auto] md:items-center md:gap-10 md:px-6 md:py-10"
                >
                  <h3 className="display text-3xl transition-transform duration-500 group-hover:translate-x-2 md:text-[2.6rem]">
                    {s.titre}
                  </h3>
                  <p className="max-w-xl leading-relaxed text-ink/75 transition-colors duration-500 group-hover:text-paper/80">
                    {s.resume}
                  </p>
                  <span className="flex size-12 items-center justify-center rounded-full border border-ink/25 transition-all duration-500 group-hover:border-bronze group-hover:bg-bronze group-hover:text-ink">
                    <ArrowUpRight className="size-5" />
                  </span>
                </Link>
              </li>
            ))}
          </ul>
        </div>
      </section>

      {/* Expertises */}
      <section className="bg-ink text-paper">
        <div className="mx-auto max-w-[1400px] px-5 py-24 md:px-10 md:py-40">
          <p className="eyebrow" data-reveal>
            Expertises
          </p>
          <h2 className="display mt-6 max-w-4xl text-[2.7rem] md:text-7xl" data-lines>
            <span className="line-mask">
              <span>Trois façons de travailler,</span>
            </span>
            <span className="line-mask">
              <span>
                <em>une seule exigence.</em>
              </span>
            </span>
          </h2>
          <div className="mt-16 grid gap-px overflow-hidden rounded-2xl bg-white/10 md:mt-24 md:grid-cols-3">
            {expertises.map((e, i) => (
              <article key={e.titre} className="bg-ink p-8 md:p-10" data-reveal data-reveal-delay={String(i * 0.1)}>
                <span aria-hidden className="block h-px w-10 bg-bronze" />
                <h3 className="display mt-8 text-3xl md:text-4xl">{e.titre}</h3>
                <p className="mt-5 leading-relaxed text-paper/75">{e.texte}</p>
              </article>
            ))}
          </div>
          <Link href="/expertises" className="fil mt-12 inline-flex items-center gap-2 text-[0.95rem] text-bronze-light" data-reveal>
            Notre méthode en détail <ArrowUpRight className="size-4" />
          </Link>
        </div>
      </section>

      {/* Réalisations */}
      <section className="bg-ink text-paper">
        <div className="mx-auto max-w-[1400px] px-5 pb-24 md:px-10 md:pb-40">
          <div className="flex items-end justify-between gap-6">
            <h2 className="display text-5xl md:text-7xl" data-lines>
              <span className="line-mask">
                <span>Réalisations</span>
              </span>
            </h2>
            <p className="mb-2 max-w-xs text-right text-sm text-paper/60">Études de cas fictives, écrites pour la démonstration.</p>
          </div>
          <div className="mt-12 grid gap-6 md:mt-16 md:grid-cols-3">
            {realisations.map((r, i) => (
              <Link
                key={r.slug}
                href={`/realisations#${r.slug}`}
                className={`group block ${i === 1 ? "md:mt-20" : ""}`}
                data-reveal
                data-reveal-delay={String(i * 0.1)}
              >
                <div className="relative aspect-[4/5] overflow-hidden rounded-xl">
                  <EtudeVisuel
                    teinte={r.teinte}
                    className="h-full w-full transition-transform duration-[1200ms] ease-[cubic-bezier(0.22,1,0.36,1)] group-hover:scale-[1.06]"
                  />
                  <span className="absolute left-4 top-4 rounded-full bg-ink/70 px-3 py-1 text-xs text-paper backdrop-blur">
                    {r.secteur}
                  </span>
                </div>
                <div className="mt-5 border-t border-white/15 pt-4">
                  <p className="text-sm text-paper/60">{r.client}</p>
                  <h3 className="display mt-2 text-3xl">
                    <span className="fil">{r.titre}</span>
                  </h3>
                </div>
              </Link>
            ))}
          </div>
        </div>
      </section>

      {/* Valeurs */}
      <section className="on-paper bg-paper">
        <div className="mx-auto grid max-w-[1400px] gap-14 px-5 py-24 md:grid-cols-[1fr_1.4fr] md:gap-20 md:px-10 md:py-40">
          <div>
            <p className="eyebrow" data-reveal>
              Valeurs
            </p>
            <h2 className="display mt-6 text-5xl md:sticky md:top-32 md:text-7xl" data-lines>
              <span className="line-mask">
                <span>Ce à quoi</span>
              </span>
              <span className="line-mask">
                <span>
                  nous <em>tenons.</em>
                </span>
              </span>
            </h2>
          </div>
          <dl>
            {valeurs.map((v) => (
              <div key={v.titre} className="grid gap-3 border-t border-ink/15 py-8 md:grid-cols-[14rem_1fr] md:py-10" data-reveal>
                <dt className="display text-4xl">{v.titre}</dt>
                <dd className="text-lg leading-relaxed text-ink/75">{v.texte}</dd>
              </div>
            ))}
          </dl>
        </div>
      </section>

      {/* Appel à l'action */}
      <section className="relative overflow-hidden bg-bronze text-ink">
        <div className="mx-auto max-w-[1400px] px-5 py-24 md:px-10 md:py-36">
          <h2 className="display text-[13vw] md:text-[8.5vw] xl:text-[8rem]" data-lines>
            <span className="line-mask">
              <span>Parlons de ce</span>
            </span>
            <span className="line-mask">
              <span>qui vous occupe.</span>
            </span>
          </h2>
          <div className="mt-10 flex flex-wrap items-center gap-6" data-reveal>
            <Link
              href="/contact"
              className="group inline-flex items-center gap-3 rounded-full bg-ink px-8 py-4 text-paper transition-colors duration-300 hover:bg-paper hover:text-ink"
            >
              Prendre contact
              <ArrowUpRight className="size-4 transition-transform duration-300 group-hover:-translate-y-0.5 group-hover:translate-x-0.5" />
            </Link>
            <p className="max-w-sm text-[0.95rem] leading-relaxed text-ink/80">
              Un premier échange de trente minutes, sans engagement, pour voir si nous pouvons vous être utiles.
            </p>
          </div>
        </div>
      </section>
    </>
  );
}
