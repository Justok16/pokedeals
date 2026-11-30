import { ImageResponse } from "next/og";
import { readFile } from "node:fs/promises";
import { join } from "node:path";

export const alt = "NOVA CORPORATE : décider juste, avancer net.";
export const size = { width: 1200, height: 630 };
export const contentType = "image/png";

/** Image affichée quand une page du site est partagée (réseaux sociaux, messageries). */
export default async function Image() {
  // Polices copiées dans le projet (licence OFL jointe) : l'image ne dépend pas de node_modules une fois le site déployé.
  const dossier = join(process.cwd(), "assets/polices");
  const [romain, italique] = await Promise.all([
    readFile(join(dossier, "cormorant-garamond-latin-400-normal.woff")),
    readFile(join(dossier, "cormorant-garamond-latin-400-italic.woff")),
  ]);
  return new ImageResponse(
    (
      <div
        style={{
          width: "100%",
          height: "100%",
          display: "flex",
          flexDirection: "column",
          justifyContent: "space-between",
          padding: 72,
          background: "linear-gradient(135deg, #101010 55%, #2a2114)",
          color: "#f4f2ed",
          fontFamily: "Cormorant",
        }}
      >
        <div style={{ display: "flex", alignItems: "center", fontSize: 30, letterSpacing: 2 }}>
          <div style={{ width: 56, height: 2, background: "#a58a62", marginRight: 22 }} />
          NOVA CORPORATE
        </div>
        <div style={{ display: "flex", flexDirection: "column", fontSize: 132, lineHeight: 1 }}>
          <div>Décider juste,</div>
          <div style={{ display: "flex" }}>
            avancer&nbsp;<span style={{ fontStyle: "italic", color: "#c9b08a" }}>net.</span>
          </div>
        </div>
        <div style={{ display: "flex", fontSize: 28, color: "#c9b08a" }}>Conseil, innovation et solutions professionnelles</div>
      </div>
    ),
    {
      ...size,
      fonts: [
        { name: "Cormorant", data: romain, style: "normal", weight: 400 },
        { name: "Cormorant", data: italique, style: "italic", weight: 400 },
      ],
    },
  );
}
