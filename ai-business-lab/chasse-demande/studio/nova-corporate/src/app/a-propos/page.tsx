import { PageIntro } from "@/components/site/page-intro";
import { Appel } from "@/components/site/appel";
import { Thread } from "@/components/site/thread";
import { equipe, valeurs } from "@/content/site";
import { meta } from "@/lib/meta";

export const metadata = meta({
  titre: "À propos",
  description:
    "Nova, un cabinet à taille humaine : son histoire, ses quatre valeurs et son équipe. Entreprise et profils fictifs, créés pour la démonstration.",
  chemin: "/a-propos",
});

export default function APropos() {
  return (
    <>
      <PageIntro
        surtitre="À propos"
        lignes={["Une maison", <em key="e">de conseil.</em>]}
        intro="Nova est née d’une conviction simple : une direction a besoin de moins de rapports et de plus de décisions tenues."
      />

      <section className="on-paper relative bg-paper">
        <Thread />
        <div className="relative mx-auto grid max-w-[1400px] gap-12 px-5 py-24 md:grid-cols-[1fr_1.3fr] md:gap-20 md:px-10 md:py-40">
          <div>
            <p className="eyebrow" data-reveal>
              Notre histoire
            </p>
            <h2 className="display mt-6 text-5xl md:text-6xl" data-lines>
              <span className="line-mask">
                <span>Petite équipe,</span>
              </span>
              <span className="line-mask">
                <span>
                  <em>grandes exigences.</em>
                </span>
              </span>
            </h2>
          </div>
          <div className="space-y-6 text-lg leading-relaxed" data-reveal>
            <p>
              Les associés de Nova ont dirigé des équipes avant de conseiller. Ils savent ce que coûte une décision repoussée et ce que
              vaut une recommandation qui ne sera jamais appliquée.
            </p>
            <p className="text-ink/75">
              Le cabinet reste volontairement petit. Chaque mission est menée par un associé, du premier entretien à la dernière réunion.
              Nous prenons peu de missions à la fois, pour être présents sur chacune.
            </p>
            <p className="text-ink/75">
              Nous n’avons aucun accord commercial avec un éditeur de logiciels ni avec un prestataire. Quand nous recommandons un outil,
              c’est qu’il sert votre besoin.
            </p>
          </div>
        </div>
      </section>

      <section className="on-paper bg-paper">
        <div className="mx-auto max-w-[1400px] px-5 pb-24 md:px-10 md:pb-40">
          <h2 className="display border-b border-ink/15 pb-8 text-5xl md:text-7xl" data-lines>
            <span className="line-mask">
              <span>Nos valeurs</span>
            </span>
          </h2>
          <dl className="grid md:grid-cols-2 md:gap-x-20">
            {valeurs.map((v) => (
              <div key={v.titre} className="border-b border-ink/15 py-9" data-reveal>
                <dt className="display text-4xl">{v.titre}</dt>
                <dd className="mt-3 text-lg leading-relaxed text-ink/75">{v.texte}</dd>
              </div>
            ))}
          </dl>
        </div>
      </section>

      <section className="bg-ink text-paper">
        <div className="mx-auto max-w-[1400px] px-5 py-24 md:px-10 md:py-36">
          <div className="flex flex-wrap items-end justify-between gap-6">
            <h2 className="display text-5xl md:text-7xl" data-lines>
              <span className="line-mask">
                <span>L’équipe</span>
              </span>
            </h2>
            <p className="mb-2 max-w-xs text-sm text-paper/65 sm:text-right">Profils fictifs, créés pour la démonstration. Aucune personne réelle.</p>
          </div>
          <ul className="mt-12 grid grid-cols-2 gap-x-4 gap-y-10 md:mt-16 md:gap-6 lg:grid-cols-4">
            {equipe.map((m, i) => (
              <li key={m.nom} data-reveal data-reveal-delay={String(i * 0.08)}>
                <div className="relative flex aspect-[4/5] items-end overflow-hidden rounded-xl bg-[linear-gradient(160deg,#2a2218,#15120e_70%)] p-5">
                  <span aria-hidden className="display absolute right-3 top-1 text-[5rem] md:right-4 md:top-2 md:text-[7rem] leading-none text-bronze/35">
                    {m.nom.charAt(0)}
                  </span>
                  <span className="rounded-full bg-ink/70 px-3 py-1 text-xs text-paper backdrop-blur">Profil fictif</span>
                </div>
                <h3 className="display mt-4 text-2xl md:mt-5 md:text-3xl">{m.nom}</h3>
                <p className="mt-1 text-sm text-bronze-light">{m.role}</p>
                <p className="mt-3 text-sm leading-relaxed text-paper/75 md:text-base">{m.texte}</p>
              </li>
            ))}
          </ul>
        </div>
      </section>

      <Appel lignes={["Faisons", "connaissance."]} />
    </>
  );
}
