import React from "react";
import {
  AbsoluteFill,
  Audio,
  Easing,
  Img,
  Sequence,
  interpolate,
  spring,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import { FONT_FACE_CSS } from "./theme";

export interface AutoV8Chunk {
  start: number;
  end: number;
  text: string;
  highlight: string;
}

export interface AutoV8Beat {
  id: string;
  role: string;
  overlayShort: string;
  image?: string;
  startSec: number;
  durationSec: number;
  startFrame: number;
  durationFrames: number;
  chunks: AutoV8Chunk[];
}

export interface AutoV8Timeline {
  episodeId: string;
  topicTitle: string;
  ctaBadge: string;
  fps: number;
  totalSec: number;
  totalFrames: number;
  audioFile: string;
  beats: AutoV8Beat[];
}

const C = {
  obsidian: "#0a120c",
  forest: "#16291a",
  terra: "#c8531a",
  terraGlow: "#e8763a",
  paper: "#fbfaf8",
  sage: "#9caea0",
};

const DynamicBackdrop: React.FC<{ idx: number; dur: number; image?: string }> = ({ idx, dur, image }) => {
  const frame = useCurrentFrame();
  const scale = interpolate(frame, [0, Math.max(1, dur)], [1.02, 1.12], {
    easing: Easing.out(Easing.cubic),
  });
  if (image) {
    return (
      <AbsoluteFill style={{ backgroundColor: C.obsidian, overflow: "hidden" }}>
        <Img
          src={staticFile(image)}
          style={{
            width: "100%",
            height: "100%",
            objectFit: "cover",
            transform: `scale(${scale})`,
            filter: "brightness(1.15) contrast(1.06)",
          }}
        />
        <AbsoluteFill
          style={{
            background:
              "linear-gradient(180deg, rgba(10,18,12,0.78) 0%, rgba(10,18,12,0.16) 28%, rgba(10,18,12,0.18) 54%, rgba(10,18,12,0.92) 82%, rgba(10,18,12,0.98) 100%)",
          }}
        />
      </AbsoluteFill>
    );
  }
  const drift = interpolate(frame, [0, Math.max(1, dur)], [0, 1], { easing: Easing.inOut(Easing.sin) });
  const gx = idx % 2 === 0 ? 22 + drift * 56 : 78 - drift * 56;
  const gy = 26 + (idx % 3) * 14;
  return (
    <AbsoluteFill
      style={{
        backgroundColor: C.obsidian,
        backgroundImage: `radial-gradient(circle at ${gx}% ${gy}%, rgba(200,83,26,0.34) 0%, rgba(22,41,26,0.44) 38%, rgba(10,18,12,0.98) 76%)`,
      }}
    />
  );
};

// Kein Meta-Badge (beat.role), kein permanentes Top-Logo, keine statische Endcard -> voller Replay-Loop!
const BeatScene: React.FC<{ beat: AutoV8Beat; idx: number; totalBeats: number; ctaBadge: string }> = ({
  beat,
  idx,
  totalBeats,
  ctaBadge,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const pop = spring({ frame, fps, config: { damping: 12, stiffness: 280 } });
  const isHook = idx === 0;
  const isRehook = idx === Math.floor(totalBeats / 2);
  const isLast = idx === totalBeats - 1;
  const isFlash = isRehook && frame < 2;
  const pulse = isHook ? 1 + 0.04 * Math.sin((frame / 7) * Math.PI) * Math.max(0, 1 - frame / 22) : 1;

  return (
    <AbsoluteFill>
      <DynamicBackdrop idx={idx} dur={beat.durationFrames} image={beat.image} />
      {isFlash && <AbsoluteFill style={{ backgroundColor: C.terraGlow, opacity: 0.85 }} />}
      <div
        style={{
          position: "absolute",
          top: isHook ? 260 : 330,
          left: 72,
          right: 72,
          textAlign: "center",
          transform: `scale(${(0.92 + pop * 0.08) * pulse})`,
        }}
      >
        <div
          style={{
            fontFamily: "DM Sans, sans-serif",
            fontWeight: 900,
            fontSize: isHook ? 104 : isLast ? 82 : 76,
            lineHeight: 1.05,
            color: isHook || isRehook || isLast ? C.terraGlow : C.paper,
            textShadow: isHook
              ? "0 0 46px rgba(232,118,58,0.88), 0 12px 38px rgba(0,0,0,0.96)"
              : "0 10px 34px rgba(0,0,0,0.94)",
          }}
        >
          {isLast ? ctaBadge : beat.overlayShort}
        </div>
      </div>
    </AbsoluteFill>
  );
};

export const ConradKiAutoV8: React.FC<{ timeline: AutoV8Timeline }> = ({ timeline }) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const t = frame / fps;
  const progress = frame / Math.max(1, durationInFrames);

  const allChunks = timeline.beats.flatMap((b) => b.chunks);
  const activeChunk = allChunks.find((c) => t >= c.start && t < c.end);
  const chunkFrame = activeChunk ? Math.max(0, Math.round((t - activeChunk.start) * fps)) : 0;
  const chunkPop = spring({ frame: chunkFrame, fps, config: { damping: 13, stiffness: 320 } });

  const nBeats = timeline.beats.length;
  const bMid = timeline.beats[Math.floor(nBeats / 2)];
  const bEarly = timeline.beats[Math.min(2, Math.max(0, nBeats - 2))];
  const bLate = timeline.beats[Math.max(0, nBeats - 2)];

  return (
    <AbsoluteFill style={{ backgroundColor: C.obsidian }}>
      <style>{FONT_FACE_CSS}</style>
      <Audio src={staticFile(timeline.audioFile)} volume={1.0} />
      <Audio src={staticFile("sfx/ambient_bed.wav")} volume={0.12} />

      <Sequence from={0} durationInFrames={18}><Audio src={staticFile("sfx/sub_hit.wav")} volume={0.44} /></Sequence>
      {bEarly && <Sequence from={bEarly.startFrame} durationInFrames={18}><Audio src={staticFile("sfx/sub_hit.wav")} volume={0.36} /></Sequence>}
      {bMid && <Sequence from={bMid.startFrame} durationInFrames={18}><Audio src={staticFile("sfx/sub_hit.wav")} volume={0.46} /></Sequence>}
      {bLate && <Sequence from={bLate.startFrame} durationInFrames={10}><Audio src={staticFile("sfx/pop.wav")} volume={0.34} /></Sequence>}

      {timeline.beats.map((beat, idx) => (
        <Sequence key={beat.id} from={beat.startFrame} durationInFrames={beat.durationFrames}>
          <BeatScene beat={beat} idx={idx} totalBeats={nBeats} ctaBadge={timeline.ctaBadge || "KOMMENTIER CHECK"} />
        </Sequence>
      ))}

      {activeChunk && (
        <div
          style={{
            position: "absolute",
            bottom: 815,
            left: 64,
            right: 144,
            display: "flex",
            justifyContent: "center",
            transform: `translateY(${(1 - chunkPop) * 10}px) scale(${0.94 + chunkPop * 0.06})`,
          }}
        >
          <div
            style={{
              display: "inline-flex",
              flexWrap: "wrap",
              justifyContent: "center",
              gap: "4px 16px",
              padding: "6px 14px",
              fontFamily: "DM Sans, sans-serif",
              fontWeight: 900,
              fontSize: 58,
              lineHeight: 1.12,
              letterSpacing: "-0.02em",
              textShadow: "0 4px 18px rgba(0,0,0,0.96), 0 0 32px rgba(10,18,12,0.92)",
            }}
          >
            {activeChunk.text.split(" ").map((w, i) => {
              const isHi = activeChunk.highlight.toLowerCase().includes(w.toLowerCase().replace(/[!?.,€]/g, ""));
              return (
                <span key={i} style={{ color: isHi ? C.terraGlow : C.paper, fontWeight: 900 }}>
                  {w}
                </span>
              );
            })}
          </div>
        </div>
      )}

      <div style={{ position: "absolute", top: 0, left: 0, height: 8, width: `${progress * 100}%`, backgroundColor: C.terra }} />
    </AbsoluteFill>
  );
};
