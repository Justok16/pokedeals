import { construireMessage, construireCopie, analyserMessage, b64 } from './index.js';
import assert from 'node:assert';
const m = construireMessage({ de: 'contact@dig16.fr', nomDe: 'Maximilien BOIREAU', a: ['x@exemple.fr'], sujet: 'Réponse très accentuée é', texte: 'Madame, Monsieur,\n.Ligne avec point\nÀ bientôt', pieces: [{ nom: 'a.png', type: 'image/png', base64: btoa('abc') }] });
assert(m.includes('Subject: =?UTF-8?B?'));
assert(m.includes('multipart/mixed'));
const a = analyserMessage(m);
assert.equal(a.sujet, 'Réponse très accentuée é'); assert(a.texte.includes('Madame, Monsieur'));
const qp = 'From: =?UTF-8?Q?Jos=C3=A9?= <j@x.fr>\r\nSubject: =?UTF-8?B?w6l0w6k=?=\r\nContent-Type: text/plain; charset=ISO-8859-1\r\nContent-Transfer-Encoding: quoted-printable\r\n\r\nCaf=E9 =E0 18h\r\n';
const b = analyserMessage(qp); assert.equal(b.sujet, 'été'); assert(b.texte.startsWith('Café à 18h'), b.texte); assert(b.de.startsWith('José'));
const c = construireCopie({ de: 'contact@dig16.fr', copie: 'g@exemple.fr', brut: qp, recuLe: 'maintenant' });
assert(c.includes('To: g@exemple.fr'));
console.log('tests OK');
// 10/12/2026 : en-tête de désinscription seulement pour un mail qui propose « STOP » ; identifiant de message long (date + UUID)
{
  const avec = construireMessage({ de: 'contact@dig16.fr', a: ['x@exemple.fr'], sujet: 's', texte: 'Bonjour.\nRépondez STOP pour ne plus recevoir de message.' });
  const sans = construireMessage({ de: 'contact@dig16.fr', a: ['x@exemple.fr'], sujet: 's', texte: 'Bonjour, merci pour votre réponse.' });
  const brut = (m) => (typeof m === 'string' ? m : m.brut || JSON.stringify(m));
  if (!brut(avec).includes('List-Unsubscribe: <mailto:contact@dig16.fr?subject=STOP>')) throw new Error('en-tête de désinscription absent');
  if (brut(sans).includes('List-Unsubscribe')) throw new Error('en-tête de désinscription en trop');
  if (!/Message-ID: <\d{13}\.[0-9a-f-]{36}@dig16\.fr>/.test(brut(avec))) throw new Error('identifiant de message inattendu');
  console.log('désinscription et identifiant OK');
}
// 22/12/2026 : un gros mail (photo jointe) ne doit plus faire déborder la pile, et son texte imbriqué doit être lu
{
  const { latin1 } = await import('./index.js');
  assert.equal(latin1(new Uint8Array(400000).fill(65)).length, 400000);
  const photo = 'From: Client <c@x.fr>\r\nSubject: Oui\r\nContent-Type: multipart/mixed; boundary="A"\r\n\r\n--A\r\nContent-Type: multipart/alternative; boundary="B"\r\n\r\n--B\r\nContent-Type: text/plain; charset=utf-8\r\n\r\nOui, je suis interesse.\r\n--B--\r\n--A\r\nContent-Type: image/jpeg\r\nContent-Transfer-Encoding: base64\r\n\r\n' + 'QUJD'.repeat(30000);
  assert.equal(analyserMessage(photo).texte, 'Oui, je suis interesse.');
  console.log('gros mail avec photo OK');
}
// 22/12/2026 : /sante montre l'âge de la dernière relève réussie
{
  const worker = (await import('./index.js')).default;
  const env = (v) => ({ OVH_MOT_DE_PASSE: 'x', COPIE_GMAIL: 'g', API_CLE: 'k', DB: { prepare: () => ({ bind: () => ({ first: async () => (v ? { valeur: String(v) } : null) }) }) } });
  const lire = async (v) => (await worker.fetch(new Request('https://x/sante'), env(v))).json();
  assert.equal((await lire(Date.now() - 90 * 60000)).releve_minutes, 90);
  assert.equal((await lire(null)).releve_minutes, null);
  console.log('âge de la relève OK');
}
// 30/12/2026 : une réponse envoyée seulement en HTML doit être lue (elle arrivait vide)
{
  const H = 'From: x@orange.fr\r\nSubject: Re: test\r\n';
  const lire = (x) => analyserMessage(H + x).texte;
  assert.equal(lire('Content-Type: text/html; charset=UTF-8\r\n\r\n<html><head><style>p{color:red}</style></head><body><p>Oui, montrez-moi &agrave; quoi &ccedil;a ressemble.</p><p>Merci&nbsp;!</p></body></html>'), 'Oui, montrez-moi à quoi ça ressemble.\nMerci !');
  assert.equal(lire('Content-Type: multipart/mixed; boundary="B"\r\n\r\n--B\r\nContent-Type: text/html; charset=UTF-8\r\n\r\n<div>STOP</div>\r\n--B--\r\n'), 'STOP');
  assert.equal(lire('Content-Type: multipart/alternative; boundary="B"\r\n\r\n--B\r\nContent-Type: text/plain\r\n\r\n \r\n--B\r\nContent-Type: text/html; charset=iso-8859-1\r\nContent-Transfer-Encoding: quoted-printable\r\n\r\n<div>Tr=E8s bien</div>\r\n--B--\r\n'), 'Très bien');
  assert.equal(lire('Content-Type: multipart/alternative; boundary="B"\r\n\r\n--B\r\nContent-Type: text/html\r\n\r\n<b>html</b>\r\n--B\r\nContent-Type: text/plain\r\n\r\ntexte\r\n--B--\r\n'), 'texte');
  // le « STOP » de notre propre mail, cité dessous, ne doit pas passer pour une demande d'arrêt
  const cite = lire('Content-Type: text/html\r\n\r\n<div>Oui</div><blockquote><p>Répondez STOP</p></blockquote>');
  assert.equal(cite.split(/\n\s*>/)[0].trim(), 'Oui'); assert(cite.includes('STOP'));
  assert.equal(lire('Content-Type: text/html\r\n\r\n&constructor; &#0; &#x20AC;'), '&constructor; &#0; €');
const { htmlEnTexte } = await import('./index.js');
  for (const piege of ['<!--', '<style>', '<', '<blockquote>', '&#', ' \n', '<div']) { const t0 = performance.now(); htmlEnTexte(piege.repeat(40000)); assert(performance.now() - t0 < 60, 'trop lent : ' + piege); }
  console.log('réponse en HTML seul OK');
}
