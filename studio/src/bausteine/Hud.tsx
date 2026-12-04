import React from "react";
import { AbsoluteFill, useCurrentFrame, useVideoConfig } from "remotion";
import { loadFont } from "@remotion/google-fonts/Montserrat";

const { fontFamily } = loadFont("normal", { weights: ["700"], subsets: ["latin", "latin-ext"] });

/** Kleine Anzeige oben: blinkender roter Punkt, Ort und laufende Uhr. */
export const Hud: React.FC<{ text: string; startUhr: string }> = ({ text, startUhr }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const [h, m, s] = startUhr.split(":").map(Number);
  const t = h * 3600 + m * 60 + s + Math.floor(frame / fps);
  const z = (n: number) => String(n).padStart(2, "0");
  const uhr = `${z(Math.floor(t / 3600) % 24)}:${z(Math.floor(t / 60) % 60)}:${z(t % 60)}`;
  const an = Math.floor(frame / (fps * 0.6)) % 2 === 0;
  return (
    <AbsoluteFill style={{ alignItems: "center", paddingTop: 150 }}>
      <div
        style={{
          fontFamily, fontWeight: 700, fontSize: 38, letterSpacing: 2, color: "white",
          background: "rgba(10,8,20,0.72)", border: "2px solid rgba(255,255,255,0.15)", borderRadius: 40,
          padding: "12px 34px", display: "flex", alignItems: "center", fontVariantNumeric: "tabular-nums",
        }}
      >
        <span style={{ width: 18, height: 18, borderRadius: 9, background: "#FF3B4E", marginRight: 14, opacity: an ? 1 : 0.25 }} />
        {text} · {uhr}
      </div>
    </AbsoluteFill>
  );
};
