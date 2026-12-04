/**
 * HIER BEARBEITEST DU DEIN VIDEO.
 *
 * Die Sprachzeilen stehen in src/zeilen.json. Zu jeder Zeile gehört eine Sprachdatei
 * in public/audio/zeilen/ (z. B. 01.wav). Die Länge jeder Szene richtet sich
 * automatisch nach der Länge ihrer Sprachdatei. Neue Stimme = Dateien austauschen, fertig.
 */
import zeilenJson from "./zeilen.json";

export type Zeile = {
  /** Sprachdatei in public/audio/zeilen/ */
  datei: string;
  /** Text für die Untertitel */
  text: string;
  /** Was die Stimme sagt, falls anders als der Untertitel (z. B. "drei Uhr siebzehn" statt "3:17").
   *  OmniVoice-Tags erlaubt: [pause 500ms], [slow]…[/slow], [emphasis]…[/emphasis] – sie erscheinen nie in den Untertiteln. */
  sprechtext?: string;
  /** Szenenbild im Ordner public */
  bild: string;
  /** Zoom-Richtung: "rein" (Standard) oder "raus" */
  zoom?: "rein" | "raus";
  /** Runder Türspion-Blick mit schwarzem Rand */
  tuerspion?: boolean;
  /** Vor der Zeile klopft es dreimal */
  klopfen?: boolean;
  /** Vor der Zeile klingelt es (Türklingel) */
  klingeln?: boolean;
  /** Farbe des aktuellen Worts in den Untertiteln (Standard gelb) */
  farbe?: string;
  /** Sprechtempo der Cloud-Stimme für diese Zeile (1 = normal, größer = langsamer/spannender) */
  tempo?: number;
  /** Am Ende die A/B/C-Umfrage einblenden */
  umfrage?: boolean;
  /** Geräusch zu Beginn der Zeile (Datei in public/audio/effekte/) */
  effekt?: { datei: string; lautstaerke?: number };
  /** Satz von Oma (läuft langsamer, siehe tempo) */
  oma?: boolean;
  /** Sprechtempo der Cloud-Stimme (1 = normal, größer = langsamer) */
  stimmTempo?: number;
  /** Bild mit offenem Mund: wechselt beim Sprechen mit "bild" (Lippenbewegung) */
  mundBild?: string;
  /** "angst" = Stimme zittriger/ängstlicher, Bild wackelt leicht */
  gefuehl?: "angst";
  /** leiser/gehaucht sprechen */
  leise?: boolean;
  /** "oma" = Omas Stimme statt Erzähler */
  sprecher?: "oma";
  /** klingt wie durchs Telefon */
  telefon?: boolean;
  /** Pause nach der Zeile in Sekunden (Standard 0.15) */
  pauseDanach?: number;
};

export type Untertitel = { text: string; start: number; ende: number; farbe?: string; /** Startzeit jedes Worts (Sekunden) */ woerter?: number[] };

export type Story = {
  zeilen: Zeile[];
  musik: string;
  musikLautstaerke: number;
  umfrage: { frage: string; antworten: string[]; hinweis?: string };
  /** "gelb" = wie Beispiel-Reel, "bunt" = Wörter in Türkis/Rot/Gelb/Weiß wie Mia Part 1 */
  untertitelStil?: "gelb" | "bunt" | "vorbild";
  /** Türspion-Kreis: Mitte und Radius */
  spion?: { x: number; y: number; radius: number };
  /** false = Video ohne Stimme: jede Zeile bleibt so lange stehen, wie man zum Lesen braucht */
  stimme?: boolean;
  /** Text oben im Bild, daneben läuft die Uhr (z. B. "OMAS HAUS") */
  hud?: { text: string; startUhr: string };
  /** zweite Hintergrund-Atmo (z. B. Wind) */
  atmo?: string;
  atmoLautstaerke?: number;
  /** wird beim Start automatisch aus den Sprachdateien berechnet */
  dauern?: number[];
  /** exakte Wortzeiten je Sprachdatei (aus public/audio/zeilen/timing.json, falls vorhanden) */
  wortzeiten?: Record<string, { dauer: number; woerter: number[] }>;
  /** Mund offen (1) / zu (0) je Bild (30 fps) pro Sprachdatei, aus public/audio/zeilen/mund.json */
  mund?: Record<string, number[]>;
};

export const story: Story = {
  zeilen: zeilenJson as Zeile[],
  stimme: true,
  musik: "audio/effekte/grusel-drone.wav",
  musikLautstaerke: 0.14,
  atmo: "audio/effekte/wind.wav",
  atmoLautstaerke: 0.1,
  hud: { text: "OMAS HAUS", startUhr: "03:07:00" },
  umfrage: {
    frage: "HÄTTEST DU SIE ZUGEMACHT?",
    antworten: ["JA, SOFORT", "NEIN, ICH WILL ES SEHEN", "ICH HÄTTE VERKAUFT"],
    hinweis: "ENDE · SCHREIB'S IN DIE KOMMENTARE 👇",
  },
  untertitelStil: "vorbild",
};

/** Sekunden Klopfen vor einer Zeile mit klopfen: true */
export const KLOPF_VORLAUF = 1.2;
export const KLINGEL_VORLAUF = 1.3;
export const KLOPF_ZEITEN = [0.05, 0.4, 0.75];
