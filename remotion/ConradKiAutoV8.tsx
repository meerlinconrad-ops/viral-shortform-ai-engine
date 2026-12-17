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
  ok: "#22c55e",
};

const DynamicBackdrop: React.FC<{ idx: number; dur: number }> = ({ idx, dur }) => {
  const frame = useCurrentFrame();
  const drift = interpolate(frame, [0, Math.max(1, dur)], [0, 1], { easing: Easing.inOut(Easing.sin) });
  const gx = idx % 2 === 0 ? 25 + drift * 50 : 75 - drift * 50;
  const gy = 28 + (idx % 3) * 14;
  return (
    <AbsoluteFill
      style={{
        backgroundColor: C.obsidian,
        backgroundImage: `radial-gradient(circle at ${gx}% ${gy}%, rgba(200,83,26,0.28) 0%, rgba(22,41,26,0.42) 38%, rgba(10,18,12,0.98) 76%)`,
      }}
    />
  );
};

const BeatScene: React.FC<{ beat: AutoV8Beat; idx: number; totalBeats: number; ctaBadge: string }> = ({ beat, idx, totalBeats, ctaBadge }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const pop = spring({ frame, fps, config: { damping: 12, stiffness: 260 } });
  const isHook = idx === 0;
  const isRehook = idx === Math.floor(totalBeats / 2);
  const isCta = idx === totalBeats - 1;
  const isFlash = isRehook && frame < 2;

  if (isCta) {
    return (
      <AbsoluteFill style={{ backgroundColor: C.obsidian, alignItems: "center", paddingTop: 310 }}>
        <Img
          src={staticFile("visuals/logo_dark_transparent.png")}
          style={{
            height: 260,
            marginBottom: 46,
            transform: `scale(${0.88 + pop * 0.12})`,
            filter: "drop-shadow(0 14px 36px rgba(0,0,0,0.72))",
          }}
        />
        <div
          style={{
            padding: "22px 46px",
            borderRadius: 18,
            backgroundColor: C.forest,
            border: `2.5px solid ${C.terraGlow}`,
            fontFamily: "DM Sans, sans-serif",
            fontWeight: 900,
            fontSize: 52,
            color: C.paper,
            boxShadow: "0 0 40px rgba(200,83,26,0.35)",
            marginBottom: 26,
            textAlign: "center",
            maxWidth: 880,
          }}
        >
          {ctaBadge}
        </div>
        <div style={{ fontFamily: "DM Sans, sans-serif", fontWeight: 700, fontSize: 30, color: C.sage, letterSpacing: "0.12em" }}>
          ↓ SCHREIB ES IN DIE KOMMENTARE
        </div>
      </AbsoluteFill>
    );
  }

  return (
    <AbsoluteFill>
      <DynamicBackdrop idx={idx} dur={beat.durationFrames} />
      {isFlash && <AbsoluteFill style={{ backgroundColor: C.terraGlow, opacity: 0.85 }} />}
      <div
        style={{
          position: "absolute",
          top: isHook ? 250 : 320,
          left: 72,
          right: 72,
          textAlign: "center",
          transform: `scale(${0.92 + pop * 0.08})`,
        }}
      >
        <div
          style={{
            display: "inline-block",
            padding: "8px 24px",
            borderRadius: 8,
            backgroundColor: isHook || isRehook ? "rgba(200,83,26,0.34)" : "rgba(22,41,26,0.72)",
            border: `2px solid ${isHook || isRehook ? C.terraGlow : "rgba(251,250,248,0.22)"}`,
            fontFamily: "DM Sans, sans-serif",
            fontWeight: 800,
            fontSize: 26,
            color: C.paper,
            letterSpacing: "0.14em",
            textTransform: "uppercase",
            marginBottom: 22,
          }}
        >
          {beat.role}
        </div>
        <div
          style={{
            fontFamily: "DM Sans, sans-serif",
            fontWeight: 900,
            fontSize: isHook ? 96 : 74,
            lineHeight: 1.06,
            color: isHook || isRehook ? C.terraGlow : C.paper,
            textShadow: isHook
              ? "0 0 42px rgba(232,118,58,0.82), 0 12px 36px rgba(0,0,0,0.95)"
              : "0 10px 32px rgba(0,0,0,0.92)",
          }}
        >
          {beat.overlayShort}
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
  const bLast = timeline.beats[nBeats - 1];

  return (
    <AbsoluteFill style={{ backgroundColor: C.obsidian }}>
      <style>{FONT_FACE_CSS}</style>
      <Audio src={staticFile(timeline.audioFile)} volume={1.0} />
      <Audio src={staticFile("sfx/ambient_bed.wav")} volume={0.13} />

      <Sequence from={0} durationInFrames={18}><Audio src={staticFile("sfx/sub_hit.wav")} volume={0.44} /></Sequence>
      {bEarly && <Sequence from={bEarly.startFrame} durationInFrames={18}><Audio src={staticFile("sfx/sub_hit.wav")} volume={0.38} /></Sequence>}
      {bMid && <Sequence from={bMid.startFrame} durationInFrames={18}><Audio src={staticFile("sfx/sub_hit.wav")} volume={0.46} /></Sequence>}
      {bLate && <Sequence from={bLate.startFrame} durationInFrames={10}><Audio src={staticFile("sfx/pop.wav")} volume={0.36} /></Sequence>}

      {timeline.beats.map((beat, idx) => (
        <Sequence key={beat.id} from={beat.startFrame} durationInFrames={beat.durationFrames}>
          <BeatScene beat={beat} idx={idx} totalBeats={nBeats} ctaBadge={timeline.ctaBadge || "DEINE MEINUNG?"} />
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
              fontSize: 56,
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

      {bEarly && frame >= bEarly.startFrame && frame < (bLast?.startFrame ?? 99999) && (
        <Img
          src={staticFile("visuals/logo_dark_transparent.png")}
          style={{
            position: "absolute",
            top: 165,
            left: "50%",
            transform: "translateX(-50%)",
            height: 118,
            opacity: 0.95,
          }}
        />
      )}
    </AbsoluteFill>
  );
};
