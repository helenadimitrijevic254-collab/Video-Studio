import React from "react";
import { AbsoluteFill, Easing, Img, interpolate, staticFile, useCurrentFrame, useVideoConfig } from "remotion";

export type Kamera = "rein" | "raus" | "links" | "rechts" | "ruhig";

/**
 * Szenenbild bildschirmfüllend mit ruhiger Kamerafahrt.
 * Alles, was als children übergeben wird (z. B. ein Schild), bewegt sich mit dem Bild mit.
 */
export const SzenenBild: React.FC<{
  bild: string;
  kamera?: Kamera;
  /** Wie stark gezoomt wird, 0.1 = 10 % */
  staerke?: number;
  /** Einblenden in Sekunden (0 = harter Schnitt wie im Vorbild) */
  blende?: number;
  /** Vignette 0..1 */
  vignette?: number;
  children?: React.ReactNode;
}> = ({ bild, kamera = "rein", staerke = 0.1, blende = 0.12, vignette = 0.45, children }) => {
  const frame = useCurrentFrame();
  const { durationInFrames, fps } = useVideoConfig();

  const t = interpolate(frame, [0, Math.max(1, durationInFrames - 1)], [0, 1], {
    easing: Easing.inOut(Easing.sin),
    extrapolateRight: "clamp",
  });
  let scale = 1 + staerke / 2;
  let dx = 0;
  if (kamera === "rein") scale = 1 + staerke * t;
  if (kamera === "raus") scale = 1 + staerke * (1 - t);
  if (kamera === "links" || kamera === "rechts") {
    scale = 1 + staerke;
    const weg = 1080 * staerke * 0.45;
    dx = (kamera === "links" ? 1 : -1) * interpolate(t, [0, 1], [-weg, weg]);
  }
  if (kamera === "ruhig") scale = 1 + staerke * 0.3 * t;

  const deckkraft = blende > 0 ? interpolate(frame, [0, Math.round(fps * blende)], [0, 1], { extrapolateRight: "clamp" }) : 1;

  return (
    <AbsoluteFill style={{ backgroundColor: "black", opacity: deckkraft }}>
      <AbsoluteFill style={{ transform: `translateX(${dx}px) scale(${scale})` }}>
        <Img src={staticFile(bild)} style={{ width: "100%", height: "100%", objectFit: "cover" }} />
        {children}
      </AbsoluteFill>
      <AbsoluteFill
        style={{
          background: `radial-gradient(ellipse at center, rgba(0,0,0,0) 50%, rgba(0,0,0,${vignette}) 100%)`,
        }}
      />
    </AbsoluteFill>
  );
};
