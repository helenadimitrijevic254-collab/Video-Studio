import React from "react";
import { AbsoluteFill, interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import { loadFont } from "@remotion/google-fonts/Montserrat";

const { fontFamily } = loadFont("normal", { weights: ["900"], subsets: ["latin", "latin-ext"] });
const FARBEN = ["#FFD400", "#5CE1E6", "#FFFFFF"];

/** A/B/C-Umfrage als Cliffhanger, wie in den Vorbild-Videos. */
export const Umfrage: React.FC<{ frage: string; antworten: string[]; hinweis?: string }> = ({ frage, antworten, hinweis }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const dunkel = interpolate(frame, [0, 8], [0, 0.55], { extrapolateRight: "clamp" });
  const kopf = spring({ frame, fps, config: { damping: 12 } });
  return (
    <AbsoluteFill style={{ backgroundColor: `rgba(0,0,0,${dunkel})`, alignItems: "center", paddingTop: 470 }}>
      <div
        style={{
          fontFamily, fontWeight: 900, fontSize: frage.length > 16 ? 92 : 110, color: "white", textAlign: "center", lineHeight: 1.05,
          WebkitTextStroke: "16px black", paintOrder: "stroke fill", transform: `scale(${kopf})`, marginBottom: 60,
        }}
      >
        {frage}
      </div>
      {antworten.map((a, i) => {
        const s = spring({ frame: frame - 10 - i * 7, fps, config: { damping: 12, stiffness: 180 } });
        return (
          <div
            key={i}
            style={{
              width: 860, height: 120, borderRadius: 60, background: FARBEN[i % 3], border: "8px solid black",
              display: "flex", alignItems: "center", marginBottom: 34, transform: `scale(${s})`,
              boxShadow: "0 10px 0 rgba(0,0,0,0.6)",
            }}
          >
            <div
              style={{
                width: 74, height: 74, borderRadius: 37, background: "black", color: FARBEN[i % 3], marginLeft: 22,
                display: "flex", alignItems: "center", justifyContent: "center", fontFamily, fontWeight: 900, fontSize: 46,
              }}
            >
              {String.fromCharCode(65 + i)}
            </div>
            <div style={{ flex: 1, textAlign: "center", fontFamily, fontWeight: 900, fontSize: a.length > 16 ? 46 : 54, color: "black", marginRight: 50 }}>
              {a}
            </div>
          </div>
        );
      })}
      {hinweis ? (
        <div
          style={{
            position: "absolute", bottom: 330, width: "100%", textAlign: "center", fontFamily, fontWeight: 900,
            fontSize: 50, color: "#FFD84D", WebkitTextStroke: "8px black", paintOrder: "stroke fill",
            opacity: interpolate(frame, [30, 40], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }),
          }}
        >
          {hinweis}
        </div>
      ) : null}
    </AbsoluteFill>
  );
};
