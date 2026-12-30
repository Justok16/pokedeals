// Worker Cloudflare « dig16-courrier » (05/12/2026, décision de l'utilisateur).
// 1) POST /envoyer : envoie un mail depuis contact@dig16.fr par le SMTP d'OVH (ssl0.ovh.net:465) avec copie cachée vers Gmail.
// 2) Toutes les 10 minutes : relève la boîte OVH par IMAP (ssl0.ovh.net:993, lecture seule : BODY.PEEK, aucun drapeau modifié)
//    et envoie à Gmail une copie de chaque nouveau message (original joint en .eml). Répare la réception en panne.
// Secrets (jamais dans le dépôt) : OVH_MOT_DE_PASSE (saisi par l'utilisateur dans Cloudflare), API_CLE.
// Variables : OVH_COMPTE (contact@dig16.fr), COPIE_GMAIL (adresse Gmail de copie). État : base D1 « dig16-courrier ».
const HOTE = 'ssl0.ovh.net';
const MAX_ENVOIS_PAR_JOUR = 30;
const MAX_COPIES_PAR_PASSAGE = 5;
const MAX_OCTETS_MESSAGE = 400000;
const MAX_OCTETS_COPIE = 150000; // début du message seulement : le texte est au début, les photos après
const enc = new TextEncoder();

// ---------- outils purs (testés hors Cloudflare) ----------
// Par tranches : appliquer fromCharCode à tout un gros message fait déborder la pile (panne du 17/12/2026).
export function latin1(octets) {
  let s = '';
  const pas = 0x8000;
  for (let i = 0; i < octets.length; i += pas) s += String.fromCharCode.apply(null, octets.subarray(i, i + pas));
  return s;
}
export const b64 = (octets) => btoa(latin1(octets));
export const b64texte = (t) => b64(enc.encode(t));
const plier = (s) => s.replace(/.{1,76}/g, '$&\r\n');
export function motMime(t) { return /^[\x20-\x7e]*$/.test(t) ? t : '=?UTF-8?B?' + b64texte(t) + '?='; }

export function construireMessage({ de, nomDe, a, bcc, sujet, texte, pieces = [], id, date }) {
  const front = 'dig16-' + Math.random().toString(36).slice(2) + Date.now().toString(36);
  const nomAffiche = nomDe ? motMime(nomDe) + ' ' : '';
  const entetes = [
    `From: ${nomAffiche}<${de}>`,
    `To: ${a.join(', ')}`,
    `Subject: ${motMime(sujet)}`,
    `Date: ${date || new Date().toUTCString().replace('GMT', '+0000')}`,
    // 10/12/2026 : identifiant long avec date et point (mail-tester : l'ancien « dig16-xxxx » court retirait 2,6 points, règle MSGID_RANDY de SpamAssassin)
    `Message-ID: <${id || Date.now() + '.' + crypto.randomUUID()}@dig16.fr>`,
    'MIME-Version: 1.0',
    `Content-Type: multipart/mixed; boundary="${front}"`,
  ];
  // 10/12/2026 : un mail qui propose de répondre « STOP » porte aussi l'en-tête de désinscription (RFC 2369) :
  // les messageries affichent alors un bouton « Se désabonner », plus sain qu'un signalement comme spam (conseil de mail-tester).
  if (/\bSTOP\b/.test(texte || '')) entetes.splice(entetes.length - 2, 0, `List-Unsubscribe: <mailto:${de}?subject=STOP>`);
  let corps = `--${front}\r\nContent-Type: text/plain; charset=UTF-8\r\nContent-Transfer-Encoding: base64\r\n\r\n${plier(b64texte(texte))}`;
  for (const p of pieces) {
    corps += `--${front}\r\nContent-Type: ${p.type || 'application/octet-stream'}; name="${p.nom}"\r\n` +
      `Content-Disposition: attachment; filename="${p.nom}"\r\nContent-Transfer-Encoding: base64\r\n\r\n${plier(p.base64.replace(/\s+/g, ''))}`;
  }
  corps += `--${front}--\r\n`;
  return entetes.join('\r\n') + '\r\n\r\n' + corps;
}

function decoderMotsMime(s) {
  return s.replace(/=\?([^?]+)\?([bBqQ])\?([^?]*)\?=/g, (_, charset, mode, data) => {
    try {
      let octets;
      if (mode.toLowerCase() === 'b') octets = Uint8Array.from(atob(data), (c) => c.charCodeAt(0));
      else octets = Uint8Array.from(data.replace(/_/g, ' ').replace(/=([0-9A-Fa-f]{2})/g, (m, h) => String.fromCharCode(parseInt(h, 16))), (c) => c.charCodeAt(0));
      return new TextDecoder(charset).decode(octets);
    } catch { return data; }
  });
}
function decoderCorps(corps, cte, charset) {
  try {
    let octets;
    const mode = (cte || '').toLowerCase();
    if (mode.includes('base64')) octets = Uint8Array.from(atob(corps.replace(/\s+/g, '')), (c) => c.charCodeAt(0));
    else if (mode.includes('quoted-printable')) octets = Uint8Array.from(corps.replace(/=\r?\n/g, '').replace(/=([0-9A-Fa-f]{2})/g, (m, h) => String.fromCharCode(parseInt(h, 16))), (c) => c.charCodeAt(0));
    else octets = Uint8Array.from(corps, (c) => c.charCodeAt(0) & 255);
    return new TextDecoder(charset || 'utf-8').decode(octets);
  } catch { return corps; }
}
// 30/12/2026 : certaines messageries n'envoient que du HTML ; sans ceci, un « oui » ou un « STOP » arrivait avec un texte vide.
const ENTITES = { nbsp: ' ', amp: '&', lt: '<', gt: '>', quot: '"', apos: "'", rsquo: '’', lsquo: '‘', laquo: '«', raquo: '»', hellip: '…', ndash: '–', mdash: '—', euro: '€',
  agrave: 'à', acirc: 'â', ccedil: 'ç', eacute: 'é', egrave: 'è', ecirc: 'ê', euml: 'ë', icirc: 'î', iuml: 'ï', ocirc: 'ô', ugrave: 'ù', ucirc: 'û', uuml: 'ü', oelig: 'œ',
  Agrave: 'À', Acirc: 'Â', Ccedil: 'Ç', Eacute: 'É', Egrave: 'È', Ecirc: 'Ê', Ocirc: 'Ô', OElig: 'Œ' };
// Une seule passe, sans expression à retour en arrière : 10 ms de calcul par passage, un mail piégé ne doit pas bloquer la relève.
export function htmlEnTexte(source) {
  const html = source.slice(0, 60000), bas = html.toLowerCase();
  const sauts = new Set(['br', '/p', '/div', '/tr', '/li', '/h1', '/h2', '/h3', '/h4', '/h5', '/h6', '/blockquote', 'hr']);
  const morceaux = [];
  let i = 0;
  while (i < html.length) {
    const o = html.indexOf('<', i);
    morceaux.push(html.slice(i, o < 0 ? undefined : o).replace(/\s+/g, ' '));
    if (o < 0) break;
    if (html.startsWith('<!--', o)) { const f = html.indexOf('-->', o + 4); if (f < 0) break; i = f + 3; continue; }
    const f = html.indexOf('>', o);
    if (f < 0) break;
    const nom = (bas.slice(o + 1, Math.min(f, o + 14)).match(/^\/?[a-z][a-z0-9]*/) || [''])[0];
    i = f + 1;
    if (nom === 'style' || nom === 'script' || nom === 'title') { const g = bas.indexOf('</' + nom, i); if (g < 0) break; const h = html.indexOf('>', g); if (h < 0) break; i = h + 1; }
    // le message cité (le nôtre, qui contient « répondez STOP ») passe après « > », comme dans un mail en texte
    else if (nom === 'blockquote') morceaux.push('\n> ');
    else if (sauts.has(nom)) morceaux.push('\n');
  }
  return morceaux.join('')
    .replace(/&(#x?[0-9a-f]{1,6}|[a-z]{2,8});/gi, (m, e) => {
      if (e[0] !== '#') return Object.hasOwn(ENTITES, e) ? ENTITES[e] : m;
      const n = /^#x/i.test(e) ? parseInt(e.slice(2), 16) : parseInt(e.slice(1), 10);
      return n > 0 && n < 0x110000 ? String.fromCodePoint(n) : m;
    })
    .split('\n').map((l) => l.replace(/\s+/g, ' ').trim()).join('\n').replace(/\n{3,}/g, '\n\n').trim();
}
export function analyserMessage(brut) {
  const coupe = brut.search(/\r?\n\r?\n/);
  const tete = (coupe >= 0 ? brut.slice(0, coupe) : brut).replace(/\r?\n[ \t]+/g, ' ');
  const reste = coupe >= 0 ? brut.slice(coupe).replace(/^\r?\n\r?\n/, '') : '';
  const champ = (nom) => { const m = tete.match(new RegExp('^' + nom + ':\\s*(.*)$', 'im')); return m ? decoderMotsMime(m[1].trim()) : ''; };
  const type = champ('Content-Type');
  let texte = '', html = '';
  const lim = type.match(/boundary="?([^";]+)"?/i);
  if (lim) {
    for (const partie of reste.split('--' + lim[1])) {
      const c = partie.search(/\r?\n\r?\n/);
      if (c < 0) continue;
      const th = partie.slice(0, c).replace(/\r?\n[ \t]+/g, ' ');
      // 22/12 : mail avec photo = texte rangé dans un bloc imbriqué (multipart/alternative) ; on y descend.
      if (/Content-Type:\s*multipart\//i.test(th)) { texte = analyserMessage(partie.replace(/^\r?\n/, '')).texte; if (texte) break; continue; }
      if (/Content-Type:\s*text\/plain/i.test(th)) {
        const cs = (th.match(/charset="?([^";\s]+)/i) || [])[1];
        const cte = (th.match(/Content-Transfer-Encoding:\s*(\S+)/i) || [])[1];
        texte = decoderCorps(partie.slice(c).replace(/^\r?\n\r?\n/, ''), cte, cs);
        if (texte.trim()) break;
      }
      if (!html && /Content-Type:\s*text\/html/i.test(th)) {
        const cs = (th.match(/charset="?([^";\s]+)/i) || [])[1];
        const cte = (th.match(/Content-Transfer-Encoding:\s*(\S+)/i) || [])[1];
        html = decoderCorps(partie.slice(c).replace(/^\r?\n\r?\n/, ''), cte, cs);
      }
    }
  } else if (!type || /text\/plain/i.test(type)) {
    const cs = (type.match(/charset="?([^";\s]+)/i) || [])[1];
    texte = decoderCorps(reste, champ('Content-Transfer-Encoding'), cs);
  } else if (/text\/html/i.test(type)) {
    html = decoderCorps(reste, champ('Content-Transfer-Encoding'), (type.match(/charset="?([^";\s]+)/i) || [])[1]);
  }
  if (!texte.trim() && html) texte = htmlEnTexte(html);
  return { de: champ('From'), sujet: champ('Subject') || '(sans objet)', date: champ('Date'), texte: texte.trim() };
}
// 09/12/2026 : les e-mails automatiques (npm, GitHub, lettres d'info, no-reply) ne sont plus copiés vers Gmail.
// Ils restent dans la boîte OVH. Les réponses d'absence et les avis de non-remise restent copiés (utiles pour la prospection).
export function estAutomatique(brut) {
  const coupe = brut.search(/\r?\n\r?\n/);
  const tete = (coupe >= 0 ? brut.slice(0, coupe) : brut).replace(/\r?\n[ \t]+/g, ' ');
  const champ = (nom) => { const m = tete.match(new RegExp('^' + nom + ':\\s*(.*)$', 'im')); return m ? m[1].trim() : ''; };
  const de = champ('From').toLowerCase();
  const adresse = (de.match(/<([^>]+)>/) || [null, de])[1].trim();
  if (/^(no-?reply|do-?not-?reply|ne-?pas-?repondre|notifications?|newsletter|news|info-?lettre)[.+@-]/.test(adresse)) return 'expéditeur automatique';
  if (/@(npmjs\.com|github\.com|githubusercontent\.com)$/.test(adresse)) return 'notification npm ou GitHub';
  if (/^auto-generated/i.test(champ('Auto-Submitted'))) return 'Auto-Submitted';
  if (/^(bulk|list|junk)$/i.test(champ('Precedence'))) return 'Precedence';
  if (champ('List-Unsubscribe') || champ('List-Id')) return 'liste de diffusion';
  return '';
}
export function construireCopie({ de, copie, brut, recuLe, uid }) {
  // 06/12 : plus de pièce jointe .eml (les copies avec l'original joint n'arrivaient pas dans la boîte Gmail) ; texte seul.
  const m = analyserMessage(brut);
  const extrait = m.texte ? m.texte.slice(0, 3000) : '(texte non extrait : lire l\'original dans la boîte OVH contact@dig16.fr)';
  const texte = `Message reçu sur contact@dig16.fr${recuLe ? ' le ' + recuLe : ''}.\nDe : ${m.de}\nObjet : ${m.sujet}\nDate d'origine : ${m.date}\n\n${extrait}\n\n— Copie automatique du Worker dig16-courrier. L'original reste dans la boîte OVH${uid ? ' (n° ' + uid + ')' : ''}.`;
  return construireMessage({ de, nomDe: 'Courrier DIG16', a: [copie], sujet: '[Réponse reçue] ' + m.sujet, texte });
}

// ---------- connexion TCP/TLS ----------
class Conn {
  constructor(sock) { this.sock = sock; this.r = sock.readable.getReader(); this.w = sock.writable.getWriter(); this.t = new Uint8Array(0); }
  async lire() {
    const { value, done } = await this.r.read();
    if (done) throw new Error('connexion fermée par le serveur');
    const n = new Uint8Array(this.t.length + value.length); n.set(this.t); n.set(value, this.t.length); this.t = n;
  }
  async ecrire(s) { await this.w.write(typeof s === 'string' ? enc.encode(s) : s); }
  async ligne() {
    for (;;) {
      for (let i = 0; i < this.t.length - 1; i++) {
        if (this.t[i] === 13 && this.t[i + 1] === 10) {
          const l = latin1(this.t.subarray(0, i)); this.t = this.t.subarray(i + 2); return l;
        }
      }
      await this.lire();
    }
  }
  async octets(n) {
    while (this.t.length < n) await this.lire();
    const r = this.t.slice(0, n); this.t = this.t.subarray(n); return r;
  }
  fermer() { try { this.w.releaseLock(); } catch {} try { this.sock.close(); } catch {} }
}
async function ouvrir(port) {
  const { connect } = await import('cloudflare:sockets');
  return new Conn(connect({ hostname: HOTE, port }, { secureTransport: 'on', allowHalfOpen: false }));
}

// ---------- SMTP ----------
async function repSmtp(c) {
  let l; const tout = [];
  do { l = await c.ligne(); tout.push(l); } while (l[3] === '-');
  return { code: +l.slice(0, 3), texte: tout.join(' | ') };
}
async function smtpCmd(c, cmd, codes, etiquette) {
  await c.ecrire(cmd + '\r\n');
  const r = await repSmtp(c);
  // 05/12 : ne JAMAIS mettre la commande dans l'erreur (l'identifiant et le mot de passe sont envoyés en base64 par AUTH LOGIN)
  if (!codes.includes(r.code)) throw new Error('SMTP étape « ' + (etiquette || cmd.split(' ')[0].toUpperCase().replace(/[^A-Z]/g, '')) + ' » refusée : ' + r.code + ' ' + r.texte.slice(0, 120));
  return r;
}
export async function envoyerSmtp(env, { destinataires, message }) {
  const c = await ouvrir(465);
  try {
    const g = await repSmtp(c); if (g.code !== 220) throw new Error('SMTP accueil : ' + g.texte.slice(0, 120));
    await smtpCmd(c, 'EHLO dig16.fr', [250]);
    await smtpCmd(c, 'AUTH LOGIN', [334]);
    await smtpCmd(c, b64texte(env.OVH_COMPTE), [334], 'identifiant');
    await smtpCmd(c, b64texte(env.OVH_MOT_DE_PASSE), [235], 'mot de passe');
    await smtpCmd(c, `MAIL FROM:<${env.OVH_COMPTE}>`, [250]);
    for (const d of destinataires) await smtpCmd(c, `RCPT TO:<${d}>`, [250, 251]);
    await smtpCmd(c, 'DATA', [354]);
    await c.ecrire(message.replace(/\r?\n/g, '\r\n').replace(/(^|\r\n)\./g, '$1..') + '\r\n.\r\n');
    const f = await repSmtp(c); if (f.code !== 250) throw new Error('SMTP DATA refusé : ' + f.code + ' ' + f.texte.slice(0, 120));
    try { await c.ecrire('QUIT\r\n'); } catch {}
    return f.texte.slice(0, 80);
  } finally { c.fermer(); }
}

// ---------- IMAP (lecture seule) ----------
async function imapCmd(c, tag, cmd) {
  await c.ecrire(`${tag} ${cmd}\r\n`);
  const lignes = []; const litteraux = [];
  for (;;) {
    const l = await c.ligne();
    const m = l.match(/\{(\d+)\}$/);
    if (m && !l.startsWith(tag + ' ')) {
      const n = +m[1];
      if (n > MAX_OCTETS_MESSAGE) { await c.octets(n); litteraux.push(null); lignes.push(l); continue; }
      litteraux.push(latin1(await c.octets(n)));
      lignes.push(l); continue;
    }
    if (l.startsWith(tag + ' ')) { if (!/^\S+ OK/.test(l)) throw new Error('IMAP ' + (cmd.startsWith('LOGIN') ? 'connexion' : cmd.split(' ')[0]) + ' refusé : ' + l.replace(/^\S+\s/, '').slice(0, 120)); return { lignes, litteraux }; }
    lignes.push(l);
  }
}
const guillemets = (s) => '"' + s.replace(/(["\\])/g, '\\$1') + '"';

async function etatLire(env, cle) { const r = await env.DB.prepare('SELECT valeur FROM etat WHERE cle=?').bind(cle).first(); return r ? r.valeur : null; }
async function etatEcrire(env, cle, v) { await env.DB.prepare('INSERT INTO etat(cle,valeur) VALUES(?,?) ON CONFLICT(cle) DO UPDATE SET valeur=excluded.valeur').bind(cle, String(v)).run(); }
async function journal(env, type, detail) {
  try { await env.DB.prepare('INSERT INTO journal(quand,type,detail) VALUES(?,?,?)').bind(new Date().toISOString(), type, String(detail).slice(0, 300)).run(); } catch {}
}

export async function relever(env) {
  if (!env.OVH_MOT_DE_PASSE) return { ok: false, raison: 'mot de passe OVH non encore saisi' };
  const c = await ouvrir(993);
  const bilan = { copies: 0, ignores: 0 };
  try {
    await c.ligne(); // accueil
    await imapCmd(c, 'a1', `LOGIN ${guillemets(env.OVH_COMPTE)} ${guillemets(env.OVH_MOT_DE_PASSE)}`);
    const sel = await imapCmd(c, 'a2', 'SELECT INBOX');
    const texteSel = sel.lignes.join('\n');
    const validite = (texteSel.match(/UIDVALIDITY (\d+)/) || [])[1];
    const suivant = +((texteSel.match(/UIDNEXT (\d+)/) || [])[1] || 0);
    const dernier = await etatLire(env, 'dernier_uid');
    const validiteMem = await etatLire(env, 'uidvalidity');
    if (dernier === null || validiteMem !== validite) {
      await etatEcrire(env, 'uidvalidity', validite); await etatEcrire(env, 'dernier_uid', suivant - 1);
      await journal(env, 'init', `départ à l'UID ${suivant - 1}, anciens messages non copiés`);
      return { ok: true, init: true };
    }
    const rech = await imapCmd(c, 'a3', `UID SEARCH UID ${+dernier + 1}:*`);
    const uids = (rech.lignes.find((l) => l.startsWith('* SEARCH')) || '').split(' ').slice(2).map(Number).filter((u) => u > +dernier).sort((a, b) => a - b);
    for (const uid of uids.slice(0, MAX_COPIES_PAR_PASSAGE)) {
      const f = await imapCmd(c, 'f' + uid, `UID FETCH ${uid} (BODY.PEEK[]<0.${MAX_OCTETS_COPIE}>)`);
      const brut = f.litteraux.find((x) => x !== undefined);
      if (brut === null || brut === undefined) { bilan.ignores++; await journal(env, 'ignore', `UID ${uid} trop gros ou vide`); await etatEcrire(env, 'dernier_uid', uid); continue; }
      const auto = estAutomatique(brut);
      if (auto) { bilan.ignores++; await journal(env, 'ignore', `UID ${uid} non copié (${auto}) : ${analyserMessage(brut).sujet.slice(0, 80)}`); await etatEcrire(env, 'dernier_uid', uid); continue; }
      const message = construireCopie({ de: env.OVH_COMPTE, copie: env.COPIE_GMAIL, brut, uid, recuLe: new Date().toLocaleString('fr-FR', { timeZone: 'Europe/Paris' }) });
      await envoyerSmtp(env, { destinataires: [env.COPIE_GMAIL], message });
      await etatEcrire(env, 'dernier_uid', uid); bilan.copies++;
      await journal(env, 'copie', `UID ${uid} copié vers Gmail`);
    }
    try { await c.ecrire('z LOGOUT\r\n'); } catch {}
    return { ok: true, ...bilan, restants: Math.max(0, uids.length - MAX_COPIES_PAR_PASSAGE) };
  } catch (e) {
    await journal(env, 'erreur', 'relève : ' + e.message);
    return { ok: false, raison: e.message };
  } finally { c.fermer(); }
}

// ---------- HTTP ----------
const json = (o, s = 200) => new Response(JSON.stringify(o), { status: s, headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store' } });
function autorise(req, env) {
  const h = req.headers.get('authorization') || '';
  const attendu = 'Bearer ' + (env.API_CLE || '');
  if (!env.API_CLE || h.length !== attendu.length) return false;
  let d = 0; for (let i = 0; i < h.length; i++) d |= h.charCodeAt(i) ^ attendu.charCodeAt(i);
  return d === 0;
}
async function envoisDuJour(env) {
  const jour = new Date().toISOString().slice(0, 10);
  const v = (await etatLire(env, 'envois')) || '';
  const [j, n] = v.split(':');
  return { jour, n: j === jour ? +n : 0 };
}

export default {
  async fetch(req, env) {
    const u = new URL(req.url);
    if (u.pathname === '/sante') {
      let age = null; // minutes depuis la dernière relève réussie ; null = inconnu
      try { const v = await etatLire(env, 'derniere_releve_ok'); if (v) age = Math.round((Date.now() - +v) / 60000); } catch {}
      return json({ ok: true, smtp_pret: !!env.OVH_MOT_DE_PASSE, copie_gmail: !!env.COPIE_GMAIL, cle_api: !!env.API_CLE, releve_minutes: age });
    }
    if (!autorise(req, env)) return json({ ok: false, erreur: 'non autorisé' }, 401);
    if (u.pathname === '/journal') {
      const r = await env.DB.prepare('SELECT quand,type,detail FROM journal ORDER BY id DESC LIMIT 30').all();
      return json({ ok: true, journal: r.results });
    }
    if (u.pathname === '/relever' && req.method === 'POST') return json(await relever(env));
    if (u.pathname === '/premier-uid' && req.method === 'POST') {
      // rattrapage ponctuel : UID du premier message reçu depuis une date (IMAP SINCE, ex. « 30-Nov-2026 »), lecture seule
      const depuis = u.searchParams.get('depuis') || '';
      if (!/^\d{1,2}-[A-Z][a-z]{2}-\d{4}$/.test(depuis)) return json({ ok: false, erreur: 'depuis attendu au format 30-Nov-2026' }, 400);
      const c = await ouvrir(993);
      try {
        await c.ligne();
        await imapCmd(c, 'a1', `LOGIN ${guillemets(env.OVH_COMPTE)} ${guillemets(env.OVH_MOT_DE_PASSE)}`);
        await imapCmd(c, 'a2', 'EXAMINE INBOX');
        const r = await imapCmd(c, 'a3', `UID SEARCH SINCE ${depuis}`);
        const uids = (r.lignes.find((l) => l.startsWith('* SEARCH')) || '').split(' ').slice(2).map(Number).filter(Boolean);
        try { await c.ecrire('z LOGOUT\r\n'); } catch {}
        return json({ ok: true, nombre: uids.length, premier: uids.length ? Math.min(...uids) : null });
      } catch (e) { return json({ ok: false, erreur: e.message }, 502); } finally { c.fermer(); }
    }
    if (u.pathname === '/lire' && req.method === 'POST') {
      // 06/12 : lecture directe des messages reçus (EXAMINE = lecture seule, rien n'est marqué lu), car le connecteur Gmail ne voit pas les copies
      const depuis = u.searchParams.get('depuis') || '';
      if (!/^\d{1,2}-[A-Z][a-z]{2}-\d{4}$/.test(depuis)) return json({ ok: false, erreur: 'depuis attendu au format 30-Nov-2026' }, 400);
      const c = await ouvrir(993);
      try {
        await c.ligne();
        await imapCmd(c, 'a1', `LOGIN ${guillemets(env.OVH_COMPTE)} ${guillemets(env.OVH_MOT_DE_PASSE)}`);
        const dossier = u.searchParams.get('dossier') || 'INBOX';
        if (!/^[\w .\/-]{1,60}$/.test(dossier)) return json({ ok: false, erreur: 'dossier invalide' }, 400);
        const liste = await imapCmd(c, 'a0', 'LIST "" "*"');
        const dossiers = liste.lignes.filter((l) => l.startsWith('* LIST')).map((l) => l.replace(/^\* LIST \([^)]*\) "[^"]*" /, '').replace(/^"|"$/g, ''));
        const ex = await imapCmd(c, 'a2', 'EXAMINE ' + guillemets(dossier));
        const total = +((ex.lignes.join('\n').match(/\* (\d+) EXISTS/) || [])[1] || 0);
        const r = await imapCmd(c, 'a3', `UID SEARCH SINCE ${depuis}`);
        const uids = (r.lignes.find((l) => l.startsWith('* SEARCH')) || '').split(' ').slice(2).map(Number).filter(Boolean).sort((a, b) => b - a)
          // 10/12 : « avant_uid » pour remonter plus loin que les 10 derniers (les avis npm masquaient des réponses) ; toujours en lecture seule
          .filter((x) => !u.searchParams.get('avant_uid') || x < +u.searchParams.get('avant_uid')).slice(0, 10);
        const messages = [];
        for (const uid of uids) {
          const f = await imapCmd(c, 'f' + uid, `UID FETCH ${uid} (BODY.PEEK[]<0.${MAX_OCTETS_COPIE}>)`);
          const brut = f.litteraux.find((x) => x !== undefined);
          if (!brut) { messages.push({ uid, trop_gros: true }); continue; }
          const m = analyserMessage(brut);
          messages.push({ uid, de: m.de, sujet: m.sujet, date: m.date, texte: (m.texte || '').slice(0, 1500) });
        }
        try { await c.ecrire('z LOGOUT\r\n'); } catch {}
        return json({ ok: true, dossier, total_dans_dossier: total, dossiers, nombre: messages.length, messages });
      } catch (e) { return json({ ok: false, erreur: e.message }, 502); } finally { c.fermer(); }
    }
    if (u.pathname === '/envoyer' && req.method === 'POST') {
      if (!env.OVH_MOT_DE_PASSE) return json({ ok: false, erreur: 'mot de passe OVH non encore saisi' }, 503);
      let b; try { b = await req.json(); } catch { return json({ ok: false, erreur: 'JSON invalide' }, 400); }
      const a = (b.a || []).filter((x) => /^[^\s<>@,;]+@[^\s<>@,;]+\.[a-z]{2,}$/i.test(x));
      if (!a.length || a.length > 5 || !b.sujet || !b.texte) return json({ ok: false, erreur: 'a (1 à 5 adresses), sujet et texte obligatoires' }, 400);
      const { jour, n } = await envoisDuJour(env);
      if (n >= MAX_ENVOIS_PAR_JOUR) return json({ ok: false, erreur: 'plafond quotidien atteint' }, 429);
      const message = construireMessage({ de: env.OVH_COMPTE, nomDe: b.nom_expediteur || 'Maximilien BOIREAU', a, sujet: b.sujet, texte: b.texte, pieces: b.pieces || [] });
      try {
        const rep = await envoyerSmtp(env, { destinataires: [...a, ...(b.sans_copie ? [] : [env.COPIE_GMAIL])], message });
        await etatEcrire(env, 'envois', `${jour}:${n + 1}`);
        await journal(env, 'envoi', `${a.length} destinataire(s), objet « ${b.sujet.slice(0, 60)} »`);
        return json({ ok: true, reponse_serveur: rep });
      } catch (e) { await journal(env, 'erreur', 'envoi : ' + e.message); return json({ ok: false, erreur: e.message }, 502); }
    }
    return json({ ok: false, erreur: 'inconnu' }, 404);
  },
  // 22/12/2026 : l'heure de la dernière relève réussie est gardée, pour que /sante montre une panne (celle du 17/12 était passée inaperçue)
  async scheduled(event, env, ctx) { ctx.waitUntil(relever(env).then((b) => (b.ok ? etatEcrire(env, 'derniere_releve_ok', Date.now()) : null))); },
};
