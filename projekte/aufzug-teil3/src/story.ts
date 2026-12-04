/**
 * HIER BEARBEITEST DU DEIN VIDEO (Erzähl-Stil).
 *
 * Die Sätze stehen in src/zeilen.json – ein Eintrag pro Satz bzw. Satzteil.
 * Mit Stimme: zu jeder Zeile gehört eine Sprachdatei in public/audio/zeilen/ (z. B. 01.wav),
 * die Länge jeder Zeile richtet sich dann automatisch nach der Aufnahme.
 * Ohne Stimme (stimme: false): jede Zeile steht so lange, wie man sie in zügigem Sprechtempo liest.
 */
import zeilenJson from "./zeilen.json";

export type Schild = {
  /** Text auf dem Zettel/Schild, z. B. "LASS MICH IN RUHE" (\n = neue Zeile, *Zeile* = rot) */
  text: string;
  /** Textfarbe, Standard fast schwarz; für Warnungen z. B. "#D7263D" */
  farbe?: string;
  /** Mitte des Schilds im Bild (Pixel im 1080x1920-Bild) */
  x?: number;
  y?: number;
  /** Breite in Pixeln (Standard 520) */
  breite?: number;
  /** leicht schief, in Grad (Standard -2) */
  drehung?: number;
};

export type Zeile = {
  /** Sprachdatei in public/audio/zeilen/ */
  datei: string;
  /** Wer spricht (für das Stimmen-Skript): "erzaehlerin", "hausmeister", "lotte" … */
  stimme?: string;
  /** Text für die Untertitel. *Wort* = bleibt rot (Schlüsselwort) */
  text: string;
  /** Was die Stimme sagt, falls anders als der Untertitel. OmniVoice-Tags erlaubt: [pause 500ms], [slow]…[/slow] */
  sprechtext?: string;
  /** Szenenbild im Ordner public. Gleiches Bild in Folgezeilen = eine durchgehende Einstellung */
  bild: string;
  /** Kamerabewegung der Einstellung: "rein" (Standard), "raus", "links", "rechts", "ruhig" */
  kamera?: "rein" | "raus" | "links" | "rechts" | "ruhig";
  /** Zettel/Schild mit großem Text, erscheint mit dieser Zeile und bleibt bis zum Bildwechsel */
  schild?: Schild;
  /** Gesprochener Satz einer Figur: läuft langsamer, danach eine Atempause */
  dialog?: boolean;
  /** Tempo dieser Zeile (1 = normal, größer = langsamer) */
  tempo?: number;
  /** Geräusch zu Beginn der Zeile (Datei in public/audio/effekte/) */
  effekt?: { datei: string; lautstaerke?: number };
  /** Pause nach der Zeile in Sekunden (Standard 0.2, bei Dialog 0.5) */
  pauseDanach?: number;
  /** Farbe des gerade gesprochenen Worts (Standard hellblau) */
  farbe?: string;
  // ältere Bausteine, weiterhin nutzbar:
  zoom?: "rein" | "raus";
  tuerspion?: boolean;
  klopfen?: boolean;
  klingeln?: boolean;
  umfrage?: boolean;
  oma?: boolean;
};

export type Untertitel = { text: string; start: number; ende: number; farbe?: string; /** Startzeit jedes Worts (Sekunden) */ woerter?: number[] };

export type Story = {
  zeilen: Zeile[];
  musik: string;
  musikLautstaerke: number;
  umfrage?: { frage: string; antworten: string[]; hinweis?: string };
  /** "erzaehlung" = Erzähl-Stil (Satzschreibung, aktives Wort hellblau, Schlüsselwort rot),
   *  "gelb" = wie Beispiel-Reel, "bunt" = Mia Part 1, "vorbild" = Dachboden-Stil */
  untertitelStil?: "erzaehlung" | "gelb" | "bunt" | "vorbild";
  spion?: { x: number; y: number; radius: number };
  /** false = Video ohne Stimme: jede Zeile bleibt so lange stehen, wie man zum Lesen braucht */
  stimme?: boolean;
  /** Sekunden pro Wort ohne Stimme (0.3 ≈ zügiges Erzähltempo) */
  sekundenProWort?: number;
  hud?: { text: string; startUhr: string };
  atmo?: string;
  atmoLautstaerke?: number;
  /** wird beim Start automatisch berechnet */
  dauern?: number[];
  wortzeiten?: Record<string, { dauer: number; woerter: number[] }>;
};

export const story: Story = {
  zeilen: zeilenJson as Zeile[],
  // Mit deiner OmniVoice-Stimme: python stimme_omnivoice.py, dann hier true
  stimme: true,
  sekundenProWort: 0.3,
  musik: "",
  musikLautstaerke: 0.4,
  atmo: "",
  atmoLautstaerke: 0.5,
  untertitelStil: "erzaehlung",
};

/** Sekunden Klopfen vor einer Zeile mit klopfen: true */
export const KLOPF_VORLAUF = 1.2;
export const KLINGEL_VORLAUF = 1.3;
export const KLOPF_ZEITEN = [0.05, 0.4, 0.75];
