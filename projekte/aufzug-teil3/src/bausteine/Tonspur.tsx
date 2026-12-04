import React from "react";
import { Audio, staticFile } from "remotion";

/** Voiceover in voller Lautstärke, optional leise Hintergrundmusik darunter. */
export const Tonspur: React.FC<{
  voiceover: string;
  musik?: string;
  musikLautstaerke?: number;
}> = ({ voiceover, musik, musikLautstaerke = 0.15 }) => (
  <>
    {voiceover ? <Audio src={staticFile(voiceover)} /> : null}
    {musik ? <Audio src={staticFile(musik)} volume={musikLautstaerke} loop /> : null}
  </>
);
