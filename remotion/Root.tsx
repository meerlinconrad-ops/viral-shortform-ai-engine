import React from "react";
import { Composition } from "remotion";
import { ConradKiShort } from "./ConradKiShort";
import { ConradKiV5Ep01, V5Timeline } from "./ConradKiV5Ep01";
import { ConradKiV5Ep02 } from "./ConradKiV5Ep02";
import { ConradKiV6Bussgeld } from "./ConradKiV6Bussgeld";
import { ConradKiV7KiRoi } from "./ConradKiV7KiRoi";
import { ConradKiAutoV8, AutoV8Timeline } from "./ConradKiAutoV8";
import { ConradKiV5HookProbe } from "./ConradKiV5HookProbe";
import timelineData from "./data/active_timeline.json";
import v5Ep01Data from "./data/ep01_v5_beats.json";
import v5Ep02Data from "./data/ep02_v5_beats.json";
import v6BussgeldData from "./data/ep02_bussgeld_beats.json";
import v7KiRoiData from "./data/ep03_ki_roi_beats.json";
import autoV8Data from "./data/auto_v8_active.json";
import { EpisodeTimeline } from "./types";

const timeline = timelineData as EpisodeTimeline;
const v5Ep01 = v5Ep01Data as V5Timeline;
const v5Ep02 = v5Ep02Data as V5Timeline;
const v6Bussgeld = v6BussgeldData as V5Timeline;
const v7KiRoi = v7KiRoiData as V5Timeline;
const autoV8 = autoV8Data as AutoV8Timeline;

export const RemotionRoot: React.FC = () => {
  return (
    <>
      <Composition
        id="ConradKiShort"
        component={ConradKiShort}
        durationInFrames={Math.max(30, timeline.totalFrames)}
        fps={timeline.fps || 30}
        width={timeline.width || 1080}
        height={timeline.height || 1920}
        defaultProps={{ timeline }}
      />
      <Composition
        id="ConradKiV5HookProbe"
        component={ConradKiV5HookProbe}
        durationInFrames={255}
        fps={30}
        width={1080}
        height={1920}
      />
      <Composition
        id="ConradKiV5Ep01"
        component={ConradKiV5Ep01}
        durationInFrames={Math.max(30, v5Ep01.totalFrames)}
        fps={v5Ep01.fps || 30}
        width={1080}
        height={1920}
        defaultProps={{ timeline: v5Ep01 }}
      />
      <Composition
        id="ConradKiV5Ep02"
        component={ConradKiV5Ep02}
        durationInFrames={Math.max(30, v5Ep02.totalFrames)}
        fps={v5Ep02.fps || 30}
        width={1080}
        height={1920}
        defaultProps={{ timeline: v5Ep02 }}
      />
      <Composition
        id="ConradKiV6Bussgeld"
        component={ConradKiV6Bussgeld}
        durationInFrames={Math.max(30, v6Bussgeld.totalFrames)}
        fps={v6Bussgeld.fps || 30}
        width={1080}
        height={1920}
        defaultProps={{ timeline: v6Bussgeld }}
      />
      <Composition
        id="ConradKiV7KiRoi"
        component={ConradKiV7KiRoi}
        durationInFrames={Math.max(30, v7KiRoi.totalFrames)}
        fps={v7KiRoi.fps || 30}
        width={1080}
        height={1920}
        defaultProps={{ timeline: v7KiRoi }}
      />
      <Composition
        id="ConradKiAutoV8"
        component={ConradKiAutoV8}
        durationInFrames={Math.max(30, autoV8.totalFrames)}
        fps={autoV8.fps || 30}
        width={1080}
        height={1920}
        defaultProps={{ timeline: autoV8 }}
      />
    </>
  );
};
