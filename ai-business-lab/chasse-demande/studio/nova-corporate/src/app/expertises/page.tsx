import { PageIntro } from "@/components/site/page-intro";
import { Appel } from "@/components/site/appel";
import { Thread } from "@/components/site/thread";
import { etapes, expertises, secteurs } from "@/content/site";
import { meta } from "@/lib/meta";

export const metadata = meta({
  titre: "Expertises",
  description:
    "Écouter, mesurer, transmettre : la méthode de Nova, le déroulé d’une mission en quatre étapes et les secteurs accompagnés. Entreprise fictive.",
  chemin: "/expertises",
});

export default function Expertises() {
  return (
    <>
      <PageIntro
        surtitre="Expertises"
        lignes={["Une méthode", <em key="e">en trois temps.</em>]}
        intro="Nous ne vendons pas de modèle tout fait. Nous appliquons la même discipline à chaque mission : voir, mesurer, puis passer la main."
      />

      <section className="bg-ink text-paper">
        <div className="mx-auto max-w-[1400px] px-5 pb-24 md:px-10 md:pb-36">
          <h2 className="sr-only">Nos trois principes</h2>
          <div className="grid gap-px overflow-hidden rounded-2xl bg-white/10 md:grid-cols-3">
            {expertises.map((e, i) => (
              <article key={e.titre} className="bg-ink p-8 md:p-10" data-reveal data-reveal-delay={String(i * 0.1)}>
                <span aria-hidden className="block h-px w-10 bg-bronze" />
                <h3 className="display mt-8 text-3xl md:text-4xl">{e.titre}</h3>
                <p className="mt-5 leading-relaxed text-paper/75">{e.texte}</p>
              </article>
            ))}
          </div>
        </div>
      </section>

      <section className="on-paper relative bg-paper">
        <Thread />
        <div className="relative mx-auto max-w-[1400px] px-5 py-24 md:px-10 md:py-40">
          <p className="eyebrow" data-reveal>
            Le déroulé
          </p>
          <h2 className="display mt-6 max-w-4xl text-[2.7rem] md:text-7xl" data-lines>
            <span className="line-mask">
              <span>Une mission,</span>
            </span>
            <span className="line-mask">
              <span>
                <em>quatre étapes.</em>
              </span>
            </span>
          </h2>
          <ol className="mt-14 md:mt-24">
            {etapes.map((e, i) => (
              <li key={e.titre} className="grid gap-4 border-t border-ink/15 py-9 md:grid-cols-[8rem_1fr_1.4fr] md:gap-10 md:py-12" data-reveal>
                <span className="display text-5xl text-[#8a6f48] md:text-6xl" aria-hidden>
                  0{i + 1}
                </span>
                <div>
                  <h3 className="display text-3xl md:text-4xl">{e.titre}</h3>
                  <p className="mt-2 text-sm text-ink/65">{e.duree}</p>
                </div>
                <p className="text-lg leading-relaxed text-ink/75">{e.texte}</p>
              </li>
            ))}
          </ol>
        </div>
      </section>

      <section className="bg-ink text-paper">
        <div className="mx-auto grid max-w-[1400px] gap-12 px-5 py-24 md:grid-cols-[1fr_1.4fr] md:gap-20 md:px-10 md:py-36">
          <div>
            <p className="eyebrow" data-reveal>
              Secteurs
            </p>
            <h2 className="display mt-6 text-5xl md:text-6xl" data-lines>
              <span className="line-mask">
                <span>Là où nous</span>
              </span>
              <span className="line-mask">
                <span>
                  <em>intervenons.</em>
                </span>
              </span>
            </h2>
          </div>
          <ul className="grid content-start gap-x-10 sm:grid-cols-2">
            {secteurs.map((s) => (
              <li key={s} className="border-t border-white/15 py-5 text-lg" data-reveal>
                {s}
              </li>
            ))}
          </ul>
        </div>
      </section>

      <Appel />
    </>
  );
}
