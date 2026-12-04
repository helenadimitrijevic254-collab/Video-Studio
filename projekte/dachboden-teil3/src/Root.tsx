import React from "react";
import { CalculateMetadataFunction, Composition, staticFile } from "remotion";
import { getAudioDurationInSeconds } from "@remotion/media-utils";
import { Reel } from "./Reel";
import { story, Story } from "./story";
import { zeitplan } from "./zeitplan";

const FPS = 30;

/** Lesezeit einer Zeile ohne Stimme: Sprechtempo, ca. 4 Wörter pro Sekunde, mindestens 0,8 s. */
const lesedauer = (text: string) => {
  const woerter = text.replace(/\*/g, "").split(/\s+/).filter(Boolean).length;
  return Math.min(3, Math.max(0.8, 0.26 * woerter + 0.3));
};

// Liest die Länge jeder Sprachdatei, daraus ergibt sich die Videolänge.
const berechne: CalculateMetadataFunction<Story> = async ({ props }) => {
  const dauern = props.stimme === false
    ? props.zeilen.map((z) => lesedauer(z.text) * (z.tempo ?? 1))
    : await Promise.all(props.zeilen.map((z) => getAudioDurationInSeconds(staticFile("audio/zeilen/" + z.datei))));
  let wortzeiten: Story["wortzeiten"] = undefined;
  try {
    const res = await fetch(staticFile("audio/zeilen/timing.json"));
    if (res.ok) wortzeiten = await res.json();
  } catch {
    // keine Wortzeiten vorhanden: Untertitel werden geschätzt
  }
  let mund: Story["mund"] = undefined;
  try {
    const res = await fetch(staticFile("audio/zeilen/mund.json"));
    if (res.ok) mund = await res.json();
  } catch {
    // keine Mundbewegung
  }
  const mitDauern = { ...props, dauern, wortzeiten, mund };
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
