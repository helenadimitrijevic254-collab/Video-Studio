import React from "react";
import { AbsoluteFill, Img, interpolate, staticFile, useCurrentFrame, useVideoConfig } from "remotion";

/** Ein Szenenbild, das bildschirmfüllend angezeigt wird und langsam zoomt (Ken-Burns-Effekt). */
export const SzenenBild: React.FC<{
  bild: string;
  zoom?: "rein" | "raus";
  /** Wie stark gezoomt wird, 0.12 = 12 % */
  staerke?: number;
  /** Bild mit offenem Mund (wird eingeblendet, solange offen=true) */
  bildOffen?: string;
  offen?: boolean;
  /** leichtes Angst-Wackeln */
  zittern?: boolean;
}> = ({ bild, zoom = "rein", staerke = 0.12, bildOffen, offen, zittern }) => {
  const frame = useCurrentFrame();
  const { durationInFrames, fps } = useVideoConfig();

  const fortschritt = frame / Math.max(1, durationInFrames - 1);
  const [von, bis] = zoom === "rein" ? [1, 1 + staerke] : [1 + staerke, 1];
  const scale = interpolate(fortschritt, [0, 1], [von, bis]);

  // Kurzes Einblenden am Anfang jeder Szene
  const deckkraft = interpolate(frame, [0, Math.round(fps * 0.3)], [0, 1], {
    extrapolateRight: "clamp",
  });

  return (
    <AbsoluteFill style={{ backgroundColor: "black", opacity: deckkraft }}>
      {[bild, bildOffen].map((b, i) =>
        b ? (
          <Img
            key={b}
            src={staticFile(b)}
            style={{
              position: "absolute",
              width: "100%",
              height: "100%",
              objectFit: "cover",
              opacity: i === 0 || offen ? 1 : 0,
              transform: `translate(${zittern ? Math.sin(frame * 1.9) * 4 : 0}px, ${zittern ? Math.cos(frame * 2.3) * 3 : 0}px) scale(${scale})`,
            }}
          />
        ) : null
      )}
      {/* Dunkle Vignette für Thriller-Stimmung und bessere Lesbarkeit */}
      <AbsoluteFill
        style={{
          background:
            "radial-gradient(ellipse at center, rgba(0,0,0,0) 45%, rgba(0,0,0,0.75) 100%)",
        }}
      />
    </AbsoluteFill>
  );
};
