// Redirige www.<domaine> vers <domaine> (301), en gardant le chemin et les paramètres.
// Projet Cloudflare Pages « redirection-www » : on y rattache les adresses www des sites.
export function onRequest(contexte) {
  const adresse = new URL(contexte.request.url);
  if (!adresse.hostname.startsWith("www.")) {
    return new Response("Rien ici.\n", { status: 404, headers: { "Content-Type": "text/plain; charset=utf-8", "X-Robots-Tag": "noindex" } });
  }
  adresse.hostname = adresse.hostname.slice(4);
  adresse.protocol = "https:";
  adresse.port = "";
  return Response.redirect(adresse.toString(), 301);
}
