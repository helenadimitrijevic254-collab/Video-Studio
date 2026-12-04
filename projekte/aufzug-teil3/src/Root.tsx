import React from "react";
import { CalculateMetadataFunction, Composition, staticFile } from "remotion";
import { getAudioDurationInSeconds } from "@remotion/media-utils";
import { Reel } from "./Reel";
import { story, Story } from "./story";
import { zeitplan } from "./zeitplan";

const FPS = 30;

/** Lesezeit einer Zeile ohne Stimme: zügiges Sprechtempo (Standard 0,3 s pro Wort), mindestens 0,8 s. */
const lesedauer = (text: string, proWort: number) => {
  const woerter = text.replace(/\*/g, "").split(/\s+/).filter(Boolean).length;
  return Math.min(4, Math.max(0.8, proWort * woerter + 0.25));
};

// Liest die Länge jeder Sprachdatei, daraus ergibt sich die Videolänge.
const berechne: CalculateMetadataFunction<Story> = async ({ props }) => {
  const dauern = props.stimme === false
    ? props.zeilen.map((z) => lesedauer(z.text, props.sekundenProWort ?? 0.3) * (z.tempo ?? (z.dialog ? 1.5 : 1)))
    : await Promise.all(props.zeilen.map((z) => getAudioDurationInSeconds(staticFile("audio/zeilen/" + z.datei))));
  let wortzeiten: Story["wortzeiten"] = undefined;
  try {
    const res = await fetch(staticFile("audio/zeilen/timing.json"));
    if (res.ok) wortzeiten = await res.json();
  } catch {
    // keine Wortzeiten vorhanden: Untertitel werden geschätzt
  }
  const mitDauern = { ...props, dauern, wortzeiten };
  const plan = zeitplan(mitDauern);
  const ende = plan[plan.length - 1];
  return {
    durationInFrames: Math.max(1, Math.round((ende.start + ende.dauer) * FPS)),
    props: mitDauern,
  };
};

export const RemotionRoot: React.FC = () => (
  <Composition
    id="Reel"
    component={Reel}
    width={1080}
    height={1920}
    fps={FPS}
    durationInFrames={FPS * 10}
    defaultProps={story}
    calculateMetadata={berechne}
  />
);
