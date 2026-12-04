import { KLINGEL_VORLAUF, KLOPF_VORLAUF, Story, Untertitel } from "./story";

export type Abschnitt = {
  start: number; // Sekunden
  dauer: number;
  sprachStart: number; // absolut
  sprachDauer: number;
};

/** Berechnet Start und Länge jeder Zeile aus den Sprachdauern. */
export const zeitplan = (story: Story): Abschnitt[] => {
  let t = 0;
  return story.zeilen.map((z, i) => {
    const sprach = story.dauern?.[i] ?? 2.5;
    const vor = z.klopfen ? KLOPF_VORLAUF : z.klingeln ? KLINGEL_VORLAUF : 0;
    const dauer = vor + sprach + (z.pauseDanach ?? (z.dialog ? 0.5 : 0.2));
    const a = { start: t, dauer, sprachStart: t + vor, sprachDauer: sprach };
    t += dauer;
    return a;
  });
};

/** Entfernt OmniVoice-Tags wie [pause 500ms], [slow], [emphasis] (die gehören nie in die Untertitel). */
export const ohneTags = (t: string) => t.replace(/\[[^\]]*\]/g, " ").replace(/\*/g, "").replace(/\s+/g, " ").trim();

/**
 * Zeitachse des Sprechtexts: Startzeit (Anteil 0..1) jedes Worts.
 * Pausen-Tags werden mitgerechnet, damit die Untertitel nach einer Pause nicht zu früh kommen.
 */
const wortStarts = (sprech: string, dauer: number): number[] => {
  const teile = sprech.replace(/\[(?!pause)[^\]]*\]/g, " ").split(/(\[pause \d+ms\])/);
  const stuecke: { laenge: number; pause: number }[] = [];
  for (const t of teile) {
    const m = t.match(/\[pause (\d+)ms\]/);
    if (m) stuecke.push({ laenge: 0, pause: Number(m[1]) / 1000 });
    else for (const w of t.split(/\s+/).filter(Boolean)) stuecke.push({ laenge: w.length + 1, pause: 0 });
  }
  const pausen = stuecke.reduce((s, x) => s + x.pause, 0);
  const zeichen = stuecke.reduce((s, x) => s + x.laenge, 0) || 1;
  const proZeichen = Math.max(0.01, dauer - pausen) / zeichen;
  const starts: number[] = [];
  let t = 0;
  for (const x of stuecke) {
    if (x.pause) t += x.pause;
    else { starts.push(t); t += x.laenge * proZeichen; }
  }
  return starts;
};

/** Teilt jede Zeile in kurze Untertitel-Häppchen (Erzähl-Stil max. 5 Wörter/26 Zeichen, sonst 3 Wörter), Wort für Wort passend zur Stimme. */
export const untertitelAus = (story: Story, plan: Abschnitt[]): Untertitel[] => {
  const out: Untertitel[] = [];
  const erz = story.untertitelStil === "erzaehlung";
  const maxW = erz ? 5 : 3;
  const maxZ = erz ? 22 : 16;
  story.zeilen.forEach((z, i) => {
    // "200 €" und ähnliche Einheiten zusammenhalten
    const woerter = z.text.replace(/\[[^\]]*\]/g, " ").replace(/ (€|%|Uhr\b)/g, "\u00A0$1").split(/[ \t\n]+/).filter(Boolean);
    // Exakte Wortzeiten nur nutzen, wenn sie zur aktuellen Sprachdatei passen (sonst schätzen)
    const wz = story.wortzeiten?.[z.datei];
    const sprechAnzahl = ohneTags(z.sprechtext ?? z.text).split(/\s+/).filter(Boolean).length;
    const passt = wz && Math.abs(wz.dauer - plan[i].sprachDauer) < 0.15 && wz.woerter.length === sprechAnzahl;
    const starts = passt ? wz.woerter : wortStarts(z.sprechtext ?? z.text, plan[i].sprachDauer);
    const haeppchen: { text: string; ersterWort: number }[] = [];
    let akt: string[] = [];
    let erster = 0;
    woerter.forEach((w, k) => {
      if (!akt.length) erster = k;
      akt.push(w);
      if (akt.length >= maxW || akt.join(" ").replace(/\*/g, "").length >= maxZ || /[.,:!?“…]$/.test(w.replace(/\*/g, ""))) {
        haeppchen.push({ text: akt.join(" "), ersterWort: erster });
        akt = [];
      }
    });
    if (akt.length) haeppchen.push({ text: akt.join(" "), ersterWort: erster });
    // Wortindex im Untertitel auf Wortindex im Sprechtext abbilden (Zahlen werden anders gesprochen)
    const zuSprech = (k: number) => starts[Math.min(starts.length - 1, Math.round((k * starts.length) / woerter.length))] ?? 0;
    haeppchen.forEach((h, j) => {
      const start = plan[i].sprachStart + (j === 0 ? 0 : zuSprech(h.ersterWort));
      const ende = j === haeppchen.length - 1
        ? (erz ? Math.min(plan[i].start + plan[i].dauer - 0.05, plan[i].sprachStart + plan[i].sprachDauer + 0.12) : plan[i].start + plan[i].dauer - 0.05)
        : plan[i].sprachStart + zuSprech(haeppchen[j + 1].ersterWort);
      const n = h.text.split(/\s+/).length;
      const woerterZeit = Array.from({ length: n }, (_, k) =>
        k === 0 ? start : plan[i].sprachStart + zuSprech(h.ersterWort + k)
      );
      out.push({ text: h.text, start, ende, farbe: z.farbe, woerter: woerterZeit });
    });
  });
  return out;
};
