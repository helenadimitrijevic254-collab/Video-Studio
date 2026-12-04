import React from "react";
import { AbsoluteFill } from "remotion";

/** Runder Türspion-Rahmen: außen schwarz, weicher Rand, leichte Abdunklung zum Rand hin. */
export const Tuerspion: React.FC<{ x?: number; y?: number; radius?: number }> = ({ x = 540, y = 800, radius = 560 }) => (
  <AbsoluteFill
    style={{
      background: `radial-gradient(circle ${radius}px at ${x}px ${y}px, rgba(0,0,0,0) 0%, rgba(0,0,0,0) 72%, rgba(0,0,0,0.55) 92%, rgba(0,0,0,1) 100%)`,
    }}
  />
);
