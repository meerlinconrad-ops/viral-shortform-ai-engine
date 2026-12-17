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
import { V5Timeline } from "./ConradKiV5Ep01";
import { FONT_FACE_CSS } from "./theme";

const C = {
  obsidian: "#0a120c",
  forest: "#16291a",
  terra: "#c8531a",
  terraGlow: "#e8763a",
  paper: "#fbfaf8",
  sage: "#9caea0",
  ok: "#22c55e",
  danger: "#ef4444",
};

const CinematicStage: React.FC<{
  src: string;
  zoomFrom?: number;
  zoomTo?: number;
  durationFrames: number;
  tint?: string;
}> = ({ src, zoomFrom = 1.02, zoomTo = 1.12, durationFrames, tint }) => {
  const frame = useCurrentFrame();
  const scale = interpolate(frame, [0, Math.max(1, durationFrames)], [zoomFrom, zoomTo], {
    easing: Easing.out(Easing.cubic),
  });
  return (
    <AbsoluteFill style={{ backgroundColor: C.obsidian, overflow: "hidden" }}>
      <Img
        src={staticFile(src)}
        style={{
          width: "100%",
          height: "100%",
          objectFit: "cover",
          transform: `scale(${scale})`,
          filter: "brightness(1.16) contrast(1.06)",
        }}
      />
      <AbsoluteFill
        style={{
          background:
            "linear-gradient(180deg, rgba(10,18,12,0.84) 0%, rgba(10,18,12,0.20) 28%, rgba(10,18,12,0.20) 54%, rgba(10,18,12,0.92) 82%, rgba(10,18,12,0.98) 100%)",
        }}
      />
      {tint && <AbsoluteFill style={{ backgroundColor: tint }} />}
    </AbsoluteFill>
  );
};

// Beat 1: Cinematic Frame 0 (Chef im Dunkeln mit 3 Laptops) + 0 € Kontrast-Punch mit Bloom-Pulse
const Beat1HookTools: React.FC<{ dur: number }> = ({ dur }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const snap = spring({ frame, fps, config: { damping: 11, stiffness: 300 } });
  const pulse = 1 + 0.05 * Math.sin((frame / 8) * Math.PI) * Math.max(0, 1 - frame / 24);

  return (
    <AbsoluteFill>
      <CinematicStage src="visuals/ep03_ki_roi/scene1_laptops_shadow.jpg" zoomFrom={1.03} zoomTo={1.13} durationFrames={dur} />
      <div
        style={{
          position: "absolute",
          top: 220,
          width: "100%",
          textAlign: "center",
          transform: `scale(${(0.92 + snap * 0.08) * pulse})`,
        }}
      >
        <div
          style={{
            display: "inline-block",
            padding: "8px 26px",
            borderRadius: 8,
            backgroundColor: "rgba(200,83,26,0.34)",
            border: `2px solid ${C.terraGlow}`,
            fontFamily: "DM Sans, sans-serif",
            fontWeight: 800,
            fontSize: 30,
            color: C.paper,
            letterSpacing: "0.14em",
            marginBottom: 14,
          }}
        >
          3+ KI-TOOLS IM TEAM
        </div>
        <div
          style={{
            fontFamily: "monospace",
            fontWeight: 900,
            fontSize: 156,
            lineHeight: 0.94,
            color: C.terraGlow,
            textShadow: "0 0 46px rgba(232,118,58,0.85), 0 12px 40px rgba(0,0,0,0.95)",
          }}
        >
          + 0 €
        </div>
      </div>
    </AbsoluteFill>
  );
};

// Beat 2: Overhead Desk + laufende Abo-Rechnungen
const Beat2SetupAbos: React.FC<{ dur: number }> = ({ dur }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const items = ["ChatGPT Team", "Microsoft Copilot", "Canva / Zusatz-KI"];

  return (
    <AbsoluteFill>
      <CinematicStage src="visuals/ep03_ki_roi/scene2_subscriptions_burn.jpg" zoomFrom={1.02} zoomTo={1.10} durationFrames={dur} />
      <div
        style={{
          position: "absolute",
          top: 310,
          left: 84,
          right: 84,
          display: "flex",
          flexDirection: "column",
          gap: 18,
        }}
      >
        {items.map((label, i) => {
          const p = spring({ frame: Math.max(0, frame - i * 8), fps, config: { damping: 14, stiffness: 240 } });
          return (
            <div
              key={label}
              style={{
                display: "flex",
                justifyContent: "space-between",
                alignItems: "center",
                padding: "20px 28px",
                borderRadius: 14,
                backgroundColor: "rgba(10,18,12,0.82)",
                border: `1.5px solid rgba(232,118,58,0.45)`,
                transform: `translateX(${(1 - p) * -40}px)`,
                opacity: p,
              }}
            >
              <span style={{ fontFamily: "DM Sans, sans-serif", fontWeight: 800, fontSize: 36, color: C.paper }}>
                {label}
              </span>
              <span style={{ fontFamily: "monospace", fontWeight: 800, fontSize: 30, color: C.terraGlow }}>
                AKTIV / MONAT
              </span>
            </div>
          );
        })}
      </div>
    </AbsoluteFill>
  );
};

// Beat 3: Konto-Flatline (Umsatz bewegt sich nicht)
const Beat3TensionZero: React.FC<{ dur: number }> = ({ dur }) => {
  const frame = useCurrentFrame();
  const lineW = interpolate(frame, [0, 35], [0, 820], { extrapolateRight: "clamp", easing: Easing.out(Easing.cubic) });

  return (
    <AbsoluteFill style={{ backgroundColor: C.obsidian, justifyContent: "center", alignItems: "center" }}>
      <div
        style={{
          position: "absolute",
          top: 340,
          width: 860,
          padding: "42px 36px",
          borderRadius: 20,
          backgroundColor: "rgba(22,41,26,0.38)",
          border: `1.5px solid rgba(251,250,248,0.16)`,
        }}
      >
        <div style={{ fontFamily: "DM Sans, sans-serif", fontWeight: 700, fontSize: 28, color: C.sage, letterSpacing: "0.1em", marginBottom: 14 }}>
          MEHRUMSATZ AUF DEM KONTO
        </div>
        <div style={{ fontFamily: "monospace", fontWeight: 900, fontSize: 96, color: C.paper, marginBottom: 34 }}>
          0,00 €
        </div>
        <div style={{ width: "100%", height: 6, backgroundColor: "rgba(255,255,255,0.12)", borderRadius: 4, overflow: "hidden" }}>
          <div style={{ width: lineW, height: "100%", backgroundColor: C.terraGlow }} />
        </div>
      </div>
    </AbsoluteFill>
  );
};

// Beat 4: Blindflug-Realität (Abos vs. messbarer ROI)
const Beat4InsightBlind: React.FC<{ dur: number }> = ({ dur }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const pop = spring({ frame, fps, config: { damping: 14, stiffness: 220 } });

  return (
    <AbsoluteFill>
      <CinematicStage src="visuals/ep03_ki_roi/scene2_subscriptions_burn.jpg" zoomFrom={1.08} zoomTo={1.02} durationFrames={dur} tint="rgba(10,18,12,0.55)" />
      <div
        style={{
          position: "absolute",
          top: 340,
          left: 84,
          right: 84,
          display: "grid",
          gridTemplateColumns: "1fr 1fr",
          gap: 24,
          transform: `scale(${0.92 + pop * 0.08})`,
        }}
      >
        <div style={{ padding: "36px 26px", borderRadius: 18, backgroundColor: "rgba(10,18,12,0.88)", border: `1.5px solid ${C.sage}` }}>
          <div style={{ fontFamily: "DM Sans, sans-serif", fontWeight: 700, fontSize: 24, color: C.sage, letterSpacing: "0.08em" }}>
            KI-ABOS IM BETRIEB
          </div>
          <div style={{ fontFamily: "monospace", fontWeight: 900, fontSize: 74, color: C.paper, marginTop: 12 }}>
            ~50 %
          </div>
        </div>
        <div style={{ padding: "36px 26px", borderRadius: 18, backgroundColor: "rgba(200,83,26,0.22)", border: `2px solid ${C.terraGlow}` }}>
          <div style={{ fontFamily: "DM Sans, sans-serif", fontWeight: 700, fontSize: 24, color: C.paper, letterSpacing: "0.08em" }}>
            MESSBARER ROI
          </div>
          <div style={{ fontFamily: "monospace", fontWeight: 900, fontSize: 74, color: C.terraGlow, marginTop: 12 }}>
            ? €
          </div>
        </div>
      </div>
    </AbsoluteFill>
  );
};

// Beat 5: Der echte Fehler (Einzel-Aufgabe vs. System)
const Beat5TwistTasks: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const s1 = spring({ frame, fps, config: { damping: 14, stiffness: 250 } });
  const s2 = spring({ frame: Math.max(0, frame - 14), fps, config: { damping: 14, stiffness: 250 } });

  return (
    <AbsoluteFill style={{ backgroundColor: C.obsidian, alignItems: "center" }}>
      <div style={{ position: "absolute", top: 320, width: 860, display: "flex", flexDirection: "column", gap: 26 }}>
        <div
          style={{
            padding: "32px 36px",
            borderRadius: 18,
            backgroundColor: "rgba(239,68,68,0.12)",
            border: `2px solid ${C.danger}`,
            opacity: s1,
            transform: `translateY(${(1 - s1) * 24}px)`,
          }}
        >
          <div style={{ fontFamily: "DM Sans, sans-serif", fontWeight: 800, fontSize: 26, color: C.danger, letterSpacing: "0.1em" }}>
            ISOLIERTES TOOL-BALLERN
          </div>
          <div style={{ fontFamily: "DM Sans, sans-serif", fontWeight: 900, fontSize: 48, color: C.paper, marginTop: 8 }}>
            Nur 1 Aufgabe schneller
          </div>
        </div>
        <div
          style={{
            padding: "32px 36px",
            borderRadius: 18,
            backgroundColor: "rgba(34,197,94,0.12)",
            border: `2px solid ${C.ok}`,
            opacity: s2,
            transform: `translateY(${(1 - s2) * 24}px)`,
          }}
        >
          <div style={{ fontFamily: "DM Sans, sans-serif", fontWeight: 800, fontSize: 26, color: C.ok, letterSpacing: "0.1em" }}>
            GESCHLOSSENE KETTE
          </div>
          <div style={{ fontFamily: "DM Sans, sans-serif", fontWeight: 900, fontSize: 48, color: C.paper, marginTop: 8 }}>
            Vom Eingang bis zum Abschluss
          </div>
        </div>
      </div>
    </AbsoluteFill>
  );
};

// Beat 6: 2-Frame Re-Hook Flash + Werkstatt-Engpass
const Beat6RehookFlash: React.FC<{ dur: number }> = ({ dur }) => {
  const frame = useCurrentFrame();
  const isFlash = frame < 2;

  return (
    <AbsoluteFill>
      <CinematicStage src="visuals/ep03_ki_roi/scene3_broken_chain.jpg" zoomFrom={1.04} zoomTo={1.12} durationFrames={dur} />
      {isFlash && <AbsoluteFill style={{ backgroundColor: C.terraGlow, opacity: 0.85 }} />}
      <div style={{ position: "absolute", top: 320, width: "100%", textAlign: "center", padding: "0 72px" }}>
        <div
          style={{
            display: "inline-block",
            padding: "16px 36px",
            borderRadius: 14,
            backgroundColor: "rgba(10,18,12,0.86)",
            border: `2px solid ${C.terraGlow}`,
            fontFamily: "DM Sans, sans-serif",
            fontWeight: 900,
            fontSize: 54,
            color: C.paper,
          }}
        >
          SCHNELLERE MAIL = <span style={{ color: C.terraGlow }}>0 €</span>
        </div>
      </div>
    </AbsoluteFill>
  );
};

// Beat 7: Praxis-Beispiel Handwerk (2 Min tippen -> 3 Tage Stille)
const Beat7ExampleHandwerk: React.FC<{ dur: number }> = ({ dur }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const steps = [
    { label: "1. Angebot mit KI getippt", val: "2 MIN.", color: C.ok },
    { label: "2. Kein automatisches Nachfassen", val: "3 TAGE STILLE", color: C.terraGlow },
    { label: "3. Kunde kauft woanders", val: "AUFTRAG WEG", color: C.danger },
  ];

  return (
    <AbsoluteFill>
      <CinematicStage src="visuals/ep03_ki_roi/scene3_broken_chain.jpg" zoomFrom={1.10} zoomTo={1.04} durationFrames={dur} tint="rgba(10,18,12,0.62)" />
      <div style={{ position: "absolute", top: 310, left: 76, right: 76, display: "flex", flexDirection: "column", gap: 20 }}>
        {steps.map((st, idx) => {
          const p = spring({ frame: Math.max(0, frame - idx * 14), fps, config: { damping: 14, stiffness: 240 } });
          return (
            <div
              key={st.label}
              style={{
                display: "flex",
                justifyContent: "space-between",
                alignItems: "center",
                padding: "24px 28px",
                borderRadius: 16,
                backgroundColor: "rgba(10,18,12,0.88)",
                borderLeft: `6px solid ${st.color}`,
                opacity: p,
                transform: `translateX(${(1 - p) * 32}px)`,
              }}
            >
              <span style={{ fontFamily: "DM Sans, sans-serif", fontWeight: 700, fontSize: 32, color: C.paper }}>
                {st.label}
              </span>
              <span style={{ fontFamily: "monospace", fontWeight: 900, fontSize: 28, color: st.color }}>
                {st.val}
              </span>
            </div>
          );
        })}
      </div>
    </AbsoluteFill>
  );
};

// Beat 8: Geschlossenes System (Server Cube + 4-Step Flow)
const Beat8SolutionSystem: React.FC<{ dur: number }> = ({ dur }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const nodes = ["POSTFACH", "ANGEBOT", "NACHFASSEN", "UMSATZ"];

  return (
    <AbsoluteFill>
      <CinematicStage src="visuals/ep03_ki_roi/scene4_unified_system.jpg" zoomFrom={1.02} zoomTo={1.10} durationFrames={dur} />
      <div style={{ position: "absolute", top: 300, left: 72, right: 72, display: "flex", flexDirection: "column", gap: 16 }}>
        <div style={{ fontFamily: "DM Sans, sans-serif", fontWeight: 800, fontSize: 26, color: C.terraGlow, letterSpacing: "0.14em", textAlign: "center", marginBottom: 6 }}>
          EIN GESCHLOSSENES SYSTEM
        </div>
        <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: 16 }}>
          {nodes.map((n, i) => {
            const p = spring({ frame: Math.max(0, frame - i * 8), fps, config: { damping: 14, stiffness: 260 } });
            const isLast = i === 3;
            return (
              <div
                key={n}
                style={{
                  padding: "26px 20px",
                  borderRadius: 14,
                  textAlign: "center",
                  backgroundColor: isLast ? "rgba(34,197,94,0.18)" : "rgba(10,18,12,0.84)",
                  border: `2px solid ${isLast ? C.ok : "rgba(232,118,58,0.5)"}`,
                  fontFamily: "DM Sans, sans-serif",
                  fontWeight: 900,
                  fontSize: 34,
                  color: isLast ? C.ok : C.paper,
                  opacity: p,
                  transform: `scale(${0.9 + p * 0.1})`,
                }}
              >
                {i + 1}. {n}
              </div>
            );
          })}
        </div>
      </div>
    </AbsoluteFill>
  );
};

// Beat 9: Share-Moment
const Beat9Share: React.FC<{ dur: number }> = ({ dur }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const pop = spring({ frame, fps, config: { damping: 12, stiffness: 250 } });

  return (
    <AbsoluteFill>
      <CinematicStage src="visuals/ep03_ki_roi/scene1_laptops_shadow.jpg" zoomFrom={1.08} zoomTo={1.03} durationFrames={dur} tint="rgba(10,18,12,0.55)" />
      <div
        style={{
          position: "absolute",
          top: 360,
          left: 84,
          right: 84,
          padding: "36px 32px",
          borderRadius: 20,
          backgroundColor: "rgba(10,18,12,0.90)",
          border: `2px solid ${C.terraGlow}`,
          textAlign: "center",
          transform: `scale(${0.92 + pop * 0.08})`,
        }}
      >
        <div style={{ fontFamily: "DM Sans, sans-serif", fontWeight: 800, fontSize: 28, color: C.terraGlow, letterSpacing: "0.14em", marginBottom: 12 }}>
          WEITERLEITEN
        </div>
        <div style={{ fontFamily: "DM Sans, sans-serif", fontWeight: 900, fontSize: 50, color: C.paper, lineHeight: 1.15 }}>
          Schick das dem, der eure KI-Abos bezahlt.
        </div>
      </div>
    </AbsoluteFill>
  );
};

// Beat 10: CTA + Großes transparentes Crop-Logo + ausgewogene vertikale Balance
const Beat10Cta: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const pop = spring({ frame, fps, config: { damping: 13, stiffness: 240 } });

  return (
    <AbsoluteFill style={{ backgroundColor: C.obsidian, alignItems: "center", paddingTop: 310 }}>
      <Img
        src={staticFile("visuals/logo_dark_transparent.png")}
        style={{
          height: 265,
          marginBottom: 48,
          transform: `scale(${0.88 + pop * 0.12})`,
          filter: "drop-shadow(0 14px 36px rgba(0,0,0,0.72))",
        }}
      />
      <div
        style={{
          padding: "22px 48px",
          borderRadius: 18,
          backgroundColor: C.forest,
          border: `2.5px solid ${C.terraGlow}`,
          fontFamily: "DM Sans, sans-serif",
          fontWeight: 900,
          fontSize: 56,
          color: C.paper,
          boxShadow: "0 0 40px rgba(200,83,26,0.35)",
          marginBottom: 28,
        }}
      >
        UMSATZ ODER <span style={{ color: C.terraGlow }}>NUR ABO?</span>
      </div>
      <div
        style={{
          fontFamily: "DM Sans, sans-serif",
          fontWeight: 700,
          fontSize: 30,
          color: C.sage,
          letterSpacing: "0.12em",
        }}
      >
        ↓ SCHREIB ES IN DIE KOMMENTARE
      </div>
    </AbsoluteFill>
  );
};

export const ConradKiV7KiRoi: React.FC<{ timeline: V5Timeline }> = ({ timeline }) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const t = frame / fps;
  const progress = frame / Math.max(1, durationInFrames);

  const allChunks = timeline.beats.flatMap((b) => b.chunks);
  const activeChunk = allChunks.find((c) => t >= c.start && t < c.end);
  const chunkFrame = activeChunk ? Math.max(0, Math.round((t - activeChunk.start) * fps)) : 0;
  const chunkPop = spring({ frame: chunkFrame, fps, config: { damping: 13, stiffness: 320 } });

  const byId = (id: string) => timeline.beats.find((b) => b.id === id);
  const b4 = byId("b4_insight_blind");
  const b6 = byId("b6_rehook_flash");
  const b8 = byId("b8_solution_system");

  return (
    <AbsoluteFill style={{ backgroundColor: C.obsidian }}>
      <style>{FONT_FACE_CSS}</style>
      <Audio src={staticFile(timeline.audioFile)} volume={1.0} />
      <Audio src={staticFile("sfx/ambient_bed.wav")} volume={0.13} />

      <Sequence from={0} durationInFrames={18}><Audio src={staticFile("sfx/sub_hit.wav")} volume={0.44} /></Sequence>
      {b4 && <Sequence from={b4.startFrame} durationInFrames={18}><Audio src={staticFile("sfx/sub_hit.wav")} volume={0.38} /></Sequence>}
      {b6 && <Sequence from={b6.startFrame} durationInFrames={18}><Audio src={staticFile("sfx/sub_hit.wav")} volume={0.46} /></Sequence>}
      {b8 && <Sequence from={b8.startFrame} durationInFrames={10}><Audio src={staticFile("sfx/pop.wav")} volume={0.36} /></Sequence>}

      {timeline.beats.map((beat) => (
        <Sequence key={beat.id} from={beat.startFrame} durationInFrames={beat.durationFrames}>
          {beat.id === "b1_hook_tools" && <Beat1HookTools dur={beat.durationFrames} />}
          {beat.id === "b2_setup_abos" && <Beat2SetupAbos dur={beat.durationFrames} />}
          {beat.id === "b3_tension_zero" && <Beat3TensionZero dur={beat.durationFrames} />}
          {beat.id === "b4_insight_blind" && <Beat4InsightBlind dur={beat.durationFrames} />}
          {beat.id === "b5_twist_tasks" && <Beat5TwistTasks />}
          {beat.id === "b6_rehook_flash" && <Beat6RehookFlash dur={beat.durationFrames} />}
          {beat.id === "b7_example_handwerk" && <Beat7ExampleHandwerk dur={beat.durationFrames} />}
          {beat.id === "b8_solution_system" && <Beat8SolutionSystem dur={beat.durationFrames} />}
          {beat.id === "b9_share" && <Beat9Share dur={beat.durationFrames} />}
          {beat.id === "b10_cta" && <Beat10Cta />}
        </Sequence>
      ))}

      {/* Untertitel sauber bei bottom: 815px — edle Typo mit weichem Drop-Shadow (ohne klobige Balken) */}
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

      {b4 && frame >= b4.startFrame && frame < (timeline.beats[9]?.startFrame ?? 99999) && (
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
