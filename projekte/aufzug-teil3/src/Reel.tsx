import React from "react";
import { AbsoluteFill, Audio, Sequence, staticFile, useVideoConfig } from "remotion";
import type { Story } from "./story";
import { KLOPF_ZEITEN } from "./story";
import { zeitplan, untertitelAus } from "./zeitplan";
import { SzenenBild } from "./bausteine/SzenenBild";
import { UntertitelSpur } from "./bausteine/Untertitel";
import { Tuerspion } from "./bausteine/Tuerspion";
import { Klopfen } from "./bausteine/Klopfen";
import { Umfrage } from "./bausteine/Umfrage";
import { Hud } from "./bausteine/Hud";
import { Schild } from "./bausteine/Schild";

export const Reel: React.FC<Story> = (story) => {
  const { fps } = useVideoConfig();
  const plan = zeitplan(story);
  const untertitel = untertitelAus(story, plan);
  const f = (s: number) => Math.round(s * fps);

  // Aufeinanderfolgende Zeilen mit gleichem Bild werden zu einer Szene zusammengefasst
  const szenen: { von: number; bis: number; i: number }[] = [];
  story.zeilen.forEach((z, i) => {
    const letzte = szenen[szenen.length - 1];
    if (letzte && story.zeilen[letzte.i].bild === z.bild && i === letzte.bis + 1) letzte.bis = i;
    else szenen.push({ von: i, bis: i, i });
  });

  const umfrageIndex = story.zeilen.findIndex((z) => z.umfrage);

  return (
    <AbsoluteFill style={{ backgroundColor: "black" }}>
      {szenen.map((s) => {
        const z = story.zeilen[s.von];
        const start = plan[s.von].start;
        const ende = plan[s.bis].start + plan[s.bis].dauer;
        return (
          <Sequence key={s.von} from={f(start)} durationInFrames={Math.max(1, f(ende) - f(start))}>
            <SzenenBild bild={z.bild} kamera={z.kamera ?? z.zoom}>
              {story.zeilen.slice(s.von, s.bis + 1).map((zz, k) =>
                zz.schild ? (
                  <Sequence key={k} from={f(plan[s.von + k].start - start)} layout="none">
                    <Schild {...zz.schild} />
                  </Sequence>
                ) : null
              )}
            </SzenenBild>
            {z.tuerspion ? <Tuerspion {...(story.spion ?? {})} /> : null}
          </Sequence>
        );
      })}

      {story.zeilen.map((z, i) =>
        z.klopfen ? (
          <Sequence key={"k" + i} from={f(plan[i].start)} durationInFrames={f(plan[i].sprachStart - plan[i].start + 0.2)}>
            <Klopfen zeiten={KLOPF_ZEITEN} />
            {KLOPF_ZEITEN.map((t, j) => (
              <Sequence key={j} from={f(t)}>
                <Audio src={staticFile("audio/effekte/klopf.wav")} volume={0.9} />
              </Sequence>
            ))}
          </Sequence>
        ) : null
      )}

      {story.zeilen.map((z, i) =>
        z.klingeln ? (
          <Sequence key={"g" + i} from={f(plan[i].start + 0.05)}>
            <Audio src={staticFile("audio/effekte/klingel.wav")} volume={0.8} />
          </Sequence>
        ) : null
      )}

      {story.stimme === false ? null : story.zeilen.map((z, i) => (
        <Sequence key={"a" + i} from={f(plan[i].sprachStart)}>
          <Audio src={staticFile("audio/zeilen/" + z.datei)} />
        </Sequence>
      ))}

      {story.zeilen.map((z, i) =>
        z.effekt ? (
          <Sequence key={"e" + i} from={f(plan[i].start)}>
            <Audio src={staticFile("audio/effekte/" + z.effekt.datei)} volume={z.effekt.lautstaerke ?? 0.8} />
          </Sequence>
        ) : null
      )}

      {umfrageIndex >= 0 && story.umfrage ? (
        <Sequence from={f(plan[umfrageIndex].sprachStart + 0.2)}>
          <Umfrage frage={story.umfrage.frage} antworten={story.umfrage.antworten} hinweis={story.umfrage.hinweis} />
        </Sequence>
      ) : null}

      <UntertitelSpur stil={story.untertitelStil} abstandUnten={story.untertitelStil === "bunt" ? 400 : story.untertitelStil === "vorbild" || story.untertitelStil === "erzaehlung" ? 560 : 520} untertitel={untertitel.filter((u, i) => !(umfrageIndex >= 0 && u.start >= plan[umfrageIndex].start))} />

      {story.musik ? <Audio src={staticFile(story.musik)} volume={story.musikLautstaerke} loop /> : null}
      {story.atmo ? <Audio src={staticFile(story.atmo)} volume={story.atmoLautstaerke ?? 0.3} loop /> : null}
      {story.hud ? <Hud text={story.hud.text} startUhr={story.hud.startUhr} /> : null}
    </AbsoluteFill>
  );
};
