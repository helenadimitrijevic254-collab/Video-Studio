import React from "react";
import { AbsoluteFill, interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import { loadFont } from "@remotion/google-fonts/Montserrat";
import type { Untertitel } from "../story";

const { fontFamily } = loadFont("normal", { weights: ["800", "900"], subsets: ["latin", "latin-ext"] });
loadFont("italic", { weights: ["900"], subsets: ["latin", "latin-ext"] });

/**
 * Eingebrannte Untertitel im TikTok-Stil: groß, fett, mit schwarzer Kontur.
 * Das gerade gesprochene Wort wird farbig hervorgehoben.
 */
export const UntertitelSpur: React.FC<{
  untertitel: Untertitel[];
  /** Farbe für das aktuelle Wort */
  akzent?: string;
  /** Abstand vom unteren Rand in Pixeln (TikTok-Bedienelemente beachten!) */
  abstandUnten?: number;
  /** "gelb" (Standard) oder "bunt" wie Mia Part 1 */
  stil?: "gelb" | "bunt" | "vorbild" | "erzaehlung";
}> = ({ untertitel, akzent = "#FFD400", abstandUnten = 520, stil = "gelb" }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const sek = frame / fps;

  const aktuell = untertitel.find((u) => sek >= u.start && sek < u.ende);
  if (!aktuell) return null;

  const startFrame = Math.round(aktuell.start * fps);

  if (stil === "erzaehlung") {
    // Erzähl-Stil: normale Groß-/Kleinschreibung, weiß mit weichem Schatten,
    // gerade gesprochenes Wort hellblau, *Schlüsselwörter* dauerhaft rot. Schnelles Einblenden statt Pop.
    const roh = aktuell.text.split(/\s+/);
    const ein = interpolate(frame - startFrame, [0, 4], [0, 1], { extrapolateRight: "clamp" });
    const zeiten = aktuell.woerter && aktuell.woerter.length === roh.length ? aktuell.woerter : null;
    const aktiv = zeiten
      ? Math.max(0, zeiten.filter((t) => t <= sek).length - 1)
      : Math.min(roh.length - 1, Math.floor(((sek - aktuell.start) / (aktuell.ende - aktuell.start)) * roh.length));
    return (
      <AbsoluteFill style={{ justifyContent: "flex-end", alignItems: "center", paddingBottom: abstandUnten }}>
        <div
          style={{
            fontFamily,
            fontWeight: 800,
            fontSize: 56,
            whiteSpace: "nowrap",
            lineHeight: 1.2,
            textAlign: "center",
            color: "white",
            maxWidth: 940,
            opacity: ein,
            transform: `translateY(${(1 - ein) * 10}px)`,
            textShadow: "0 3px 0 rgba(0,0,0,0.55), 0 0 18px rgba(0,0,0,0.65), 0 0 4px rgba(0,0,0,0.9)",
          }}
        >
          {roh.map((w, i) => {
            const rot = w.includes("*");
            return (
              <span key={i} style={{ color: rot ? "#FF4D5E" : i === aktiv ? (aktuell.farbe ?? "#8CCBFF") : "white" }}>
                {w.replace(/\*/g, "")}
                {i < roh.length - 1 ? " " : ""}
              </span>
            );
          })}
        </div>
      </AbsoluteFill>
    );
  }

  const pop = spring({ frame: frame - startFrame, fps, config: { damping: 12, stiffness: 200 } });
  const scale = interpolate(pop, [0, 1], [0.8, 1]);

  // Wörter gleichmäßig über die Dauer verteilen, um das aktuelle Wort zu markieren
  const roh = aktuell.text.split(/\s+/);
  const markiert = roh.map((w) => w.includes("*"));
  const woerter = roh.map((w) => w.replace(/\*/g, ""));
  const vorbild = stil === "vorbild";
  const anteil = (sek - aktuell.start) / (aktuell.ende - aktuell.start);
  const nr = untertitel.indexOf(aktuell);
  const BUNT = ["#7DE8DC", "#FFD84D", "#FFFFFF", "#FF5C6C"];
  const grund = stil === "bunt" ? BUNT[nr % BUNT.length] : "white";
  const hervor = stil === "bunt" ? (aktuell.farbe ?? (grund === "#FF5C6C" ? "#FFD84D" : "#FF5C6C")) : (aktuell.farbe ?? akzent);
  const aktivesWort = aktuell.woerter && aktuell.woerter.length === woerter.length
    ? Math.max(0, aktuell.woerter.filter((t) => t <= sek).length - 1)
    : Math.min(woerter.length - 1, Math.floor(anteil * woerter.length));

  return (
    <AbsoluteFill
      style={{ justifyContent: "flex-end", alignItems: "center", paddingBottom: abstandUnten }}
    >
      <div
        style={{
          fontFamily,
          fontWeight: 900,
          fontSize: stil === "bunt" ? 70 : vorbild ? 96 : 76,
          fontStyle: vorbild ? "italic" : "normal",
          lineHeight: 1.15,
          textAlign: "center",
          textTransform: "uppercase",
          color: "white",
          maxWidth: 900,
          transform: `scale(${scale})`,
          WebkitTextStroke: stil === "bunt" ? "10px #111" : vorbild ? "16px black" : "14px black",
          paintOrder: "stroke fill",
          textShadow: "0 8px 24px rgba(0,0,0,0.6)",
        }}
      >
        {woerter.map((w, i) => (
          <span key={i} style={{ color: vorbild ? (markiert[i] ? (aktuell.farbe ?? "#FF3B4E") : "white") : i === aktivesWort ? hervor : grund }}>
            {w}
            {i < woerter.length - 1 ? " " : ""}
          </span>
        ))}
      </div>
    </AbsoluteFill>
  );
};
