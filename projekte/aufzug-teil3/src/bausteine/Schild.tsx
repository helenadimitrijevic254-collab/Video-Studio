import React from "react";
import { interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import { loadFont } from "@remotion/google-fonts/Montserrat";
import type { Schild as SchildTyp } from "../story";

const { fontFamily } = loadFont("normal", { weights: ["900"], subsets: ["latin", "latin-ext"] });

/** Zettel/Schild mit großem Blocktext, das kurz aufploppt und dann leicht wackelt. */
export const Schild: React.FC<SchildTyp> = ({ text, farbe = "#1a1a22", x = 540, y = 760, breite = 520, drehung = -2 }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const pop = spring({ frame, fps, config: { damping: 11, stiffness: 180 } });
  const scale = interpolate(pop, [0, 1], [0.6, 1]);
  const wackeln = Math.sin(frame / 14) * 0.6;
  const zeilen = text.split("\n");
  const laengste = Math.max(...zeilen.map((z) => z.replace(/\*/g, "").length));
  const schrift = Math.min(100, (breite * 1.08) / Math.max(4, laengste));
  return (
    <div
      style={{
        position: "absolute",
        left: x - breite / 2,
        top: y,
        width: breite,
        transform: `translateY(-50%) rotate(${drehung + wackeln}deg) scale(${scale})`,
        opacity: Math.min(1, pop * 2),
        background: "#f4f1e8",
        border: "4px solid #1b1d2b",
        boxShadow: "0 18px 40px rgba(0,0,0,0.45), inset 0 -10px 0 rgba(0,0,0,0.06)",
        padding: `${schrift * 0.5}px ${schrift * 0.3}px`,
        boxSizing: "border-box",
        textAlign: "center",
        fontFamily,
        fontWeight: 900,
        fontSize: schrift,
        lineHeight: 1.02,
        letterSpacing: 1,
        color: farbe,
        textTransform: "uppercase",
      }}
    >
      <div style={{ position: "absolute", top: -18, left: "50%", width: 110, height: 34, marginLeft: -55, background: "rgba(232,220,170,0.9)" }} />
      {zeilen.map((z, i) => (
        <div key={i} style={z.includes("*") ? { color: "#D7263D" } : undefined}>{z.replace(/\*/g, "")}</div>
      ))}
    </div>
  );
};
