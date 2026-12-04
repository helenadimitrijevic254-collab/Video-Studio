import React from "react";
import { AbsoluteFill, spring, useCurrentFrame, useVideoConfig } from "remotion";
import { loadFont } from "@remotion/google-fonts/Montserrat";

const { fontFamily } = loadFont("normal", { weights: ["900"], subsets: ["latin", "latin-ext"] });

const POS = [
  { left: 120, top: 520, rot: -12 },
  { left: 380, top: 760, rot: 8 },
  { left: 200, top: 1000, rot: -6 },
];

/** Comic-Schriftzug "KLOPF" bei jedem Klopfen, mit leichtem Wackeln des Bildes. */
export const Klopfen: React.FC<{ zeiten: number[] }> = ({ zeiten }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  return (
    <AbsoluteFill>
      {zeiten.map((t, i) => {
        const start = Math.round(t * fps);
        if (frame < start) return null;
        const s = spring({ frame: frame - start, fps, config: { damping: 9, stiffness: 260 } });
        return (
          <div
            key={i}
            style={{
              position: "absolute",
              left: POS[i % 3].left,
              top: POS[i % 3].top,
              fontFamily,
              fontWeight: 900,
              fontSize: 150,
              color: "#FFD400",
              WebkitTextStroke: "18px black",
              paintOrder: "stroke fill",
              transform: `rotate(${POS[i % 3].rot}deg) scale(${s})`,
              textShadow: "0 10px 0 #000",
            }}
          >
            KLOPF
          </div>
        );
      })}
    </AbsoluteFill>
  );
};
