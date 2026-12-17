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
};

// Filmische Nano-Banana-Bühne mit Punch-In-Bewegung ab Frame 1 + sauberem Dark-Vignette-Verlauf für Typo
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
        }}
      />
      {/* Edle dunkle Safe-Zone-Vignette oben & unten */}
      <AbsoluteFill
        style={{
          background:
            "linear-gradient(180deg, rgba(10,18,12,0.82) 0%, rgba(10,18,12,0.18) 28%, rgba(10,18,12,0.18) 54%, rgba(10,18,12,0.92) 82%, rgba(10,18,12,0.98) 100%)",
        }}
      />
      {tint && <AbsoluteFill style={{ backgroundColor: tint }} />}
    </AbsoluteFill>
  );
};

// Beat 1: ECHTE FILMISCHE SZENE ab Frame 0 (Hand hält Bußgeldbescheid) + 50.000 € Counter
const Beat1HookFine: React.FC<{ dur: number }> = ({ dur }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const snap = spring({ frame, fps, config: { damping: 12, stiffness: 280 } });
  const amount = Math.min(
    50000,
    Math.round(
      interpolate(frame, [0, 32], [5000, 50000], {
        easing: Easing.out(Easing.exp),
        extrapolateRight: "clamp",
      })
    )
  );

  return (
    <AbsoluteFill>
      <CinematicStage src="visuals/ep02_bussgeld/scene1_fine.jpg" zoomFrom={1.03} zoomTo={1.13} durationFrames={dur} />
      <div
        style={{
          position: "absolute",
          top: 230,
          width: "100%",
          textAlign: "center",
          transform: `scale(${0.92 + snap * 0.08})`,
        }}
      >
        <div
          style={{
            display: "inline-block",
            padding: "8px 24px",
            borderRadius: 8,
            backgroundColor: "rgba(200,83,26,0.28)",
            border: `1.5px solid ${C.terraGlow}`,
            fontFamily: "DM Sans, sans-serif",
            fontWeight: 800,
            fontSize: 28,
            color: C.paper,
            letterSpacing: "0.14em",
            marginBottom: 16,
          }}
        >
          DSGVO · ARTIKEL 32
        </div>
        <div
          style={{
            fontFamily: "monospace",
            fontWeight: 900,
            fontSize: 128,
            lineHeight: 0.95,
            color: C.terraGlow,
            textShadow: "0 12px 42px rgba(0,0,0,0.92)",
          }}
        >
          {amount.toLocaleString("de-DE")} €
        </div>
      </div>
    </AbsoluteFill>
  );
};

// Beat 2: Dunkles Büro bei Nacht (filmisch) + Uhrzeit 23:47
const Beat2OfficeNight: React.FC<{ dur: number }> = ({ dur }) => {
  const frame = useCurrentFrame();
  return (
    <AbsoluteFill>
      <CinematicStage src="visuals/ep02_bussgeld/scene2_office_night.jpg" zoomFrom={1.02} zoomTo={1.11} durationFrames={dur} />
      <div
        style={{
          position: "absolute",
          top: 290,
          left: 72,
          padding: "10px 24px",
          borderRadius: 10,
          backgroundColor: "rgba(10,18,12,0.72)",
          border: `1.5px solid rgba(251,250,248,0.22)`,
          fontFamily: "monospace",
          fontWeight: 800,
          fontSize: 36,
          color: C.paper,
        }}
      >
        ● 23:47 UHR · STRESS
      </div>
    </AbsoluteFill>
  );
};

// Beat 3: Kundenvertrag in Gratis-Account (Daten-Abfluss Szene 3)
const Beat3Example: React.FC<{ dur: number }> = ({ dur }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const pop = spring({ frame, fps, config: { damping: 13, stiffness: 260 } });
  return (
    <AbsoluteFill>
      <CinematicStage src="visuals/ep02_bussgeld/scene3_leak_vault.jpg" zoomFrom={1.04} zoomTo={1.14} durationFrames={dur} />
      <div
        style={{
          position: "absolute",
          top: 300,
          width: "100%",
          display: "flex",
          justifyContent: "center",
          gap: 16,
          transform: `scale(${0.9 + pop * 0.1})`,
        }}
      >
        {["KUNDENVERTRAG", "GRATIS-ACCOUNT"].map((lbl, idx) => (
          <div
            key={lbl}
            style={{
              padding: "12px 24px",
              borderRadius: 12,
              backgroundColor: idx === 1 ? "rgba(200,83,26,0.32)" : "rgba(22,41,26,0.85)",
              border: `1.5px solid ${idx === 1 ? C.terraGlow : "rgba(251,250,248,0.25)"}`,
              fontFamily: "DM Sans, sans-serif",
              fontWeight: 800,
              fontSize: 28,
              color: C.paper,
            }}
          >
            {lbl}
          </div>
        ))}
      </div>
    </AbsoluteFill>
  );
};

// Beat 4: DSGVO Art. 32 Haftung -> Geschäftsführung
const Beat4LawFact: React.FC<{ dur: number }> = ({ dur }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const slam = spring({ frame, fps, config: { damping: 11, stiffness: 280 } });
  return (
    <AbsoluteFill>
      <CinematicStage src="visuals/ep02_bussgeld/scene1_fine.jpg" zoomFrom={1.12} zoomTo={1.04} durationFrames={dur} tint="rgba(10,18,12,0.45)" />
      <AbsoluteFill style={{ justifyContent: "center", alignItems: "center", paddingBottom: 320 }}>
        <div
          style={{
            padding: "28px 46px",
            borderRadius: 20,
            backgroundColor: "rgba(22,41,26,0.92)",
            border: `2px solid ${C.terraGlow}`,
            textAlign: "center",
            transform: `scale(${1.14 - slam * 0.14})`,
          }}
        >
          <div style={{ fontFamily: "DM Sans, sans-serif", fontWeight: 700, fontSize: 30, color: C.sage, letterSpacing: "0.1em" }}>
            HAFTUNG NACH ART. 32 DSGVO
          </div>
          <div style={{ marginTop: 10, fontFamily: "DM Sans, sans-serif", fontWeight: 900, fontSize: 64, color: C.paper }}>
            GESCHÄFTS<span style={{ color: C.terraGlow }}>FÜHRUNG</span>
          </div>
        </div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

// Beat 5: 9 von 10 Betrieben — animiertes 10-Punkte-Raster
const Beat5Blindspot: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  return (
    <AbsoluteFill style={{ backgroundColor: C.obsidian, justifyContent: "center", alignItems: "center", paddingBottom: 300 }}>
      <div style={{ fontFamily: "DM Sans, sans-serif", fontWeight: 900, fontSize: 136, color: C.paper, lineHeight: 0.95 }}>
        <span style={{ color: C.terraGlow }}>9</span> / 10
      </div>
      <div style={{ display: "grid", gridTemplateColumns: "repeat(5, 76px)", gap: 20, marginTop: 36 }}>
        {Array.from({ length: 10 }, (_, i) => {
          const pop = spring({ frame: Math.max(0, frame - i * 3), fps, config: { damping: 12, stiffness: 280 } });
          const danger = i < 9;
          return (
            <div
              key={i}
              style={{
                width: 76,
                height: 76,
                borderRadius: 16,
                backgroundColor: danger ? C.terra : C.ok,
                opacity: 0.25 + pop * 0.75,
                transform: `scale(${pop})`,
                boxShadow: danger ? "0 0 24px rgba(200,83,26,0.45)" : "0 0 24px rgba(34,197,94,0.5)",
              }}
            />
          );
        })}
      </div>
    </AbsoluteFill>
  );
};

// Beat 6: RE-HOOK mit 2-Frame-Orange/White-Flash (neue Qwen-4 Pflicht-Regel!)
const Beat6RehookFlash: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  if (frame < 2) {
    return <AbsoluteFill style={{ backgroundColor: frame === 0 ? C.paper : C.terraGlow }} />;
  }
  const slam = spring({ frame: frame - 2, fps, config: { damping: 11, stiffness: 300 } });
  return (
    <AbsoluteFill style={{ backgroundColor: C.obsidian, justifyContent: "center", alignItems: "center", paddingBottom: 300 }}>
      <div
        style={{
          padding: "24px 48px",
          borderRadius: 20,
          backgroundColor: C.forest,
          border: `2px solid ${C.terraGlow}`,
          fontFamily: "DM Sans, sans-serif",
          fontWeight: 900,
          fontSize: 66,
          color: C.paper,
          transform: `scale(${1.18 - slam * 0.18})`,
        }}
      >
        VERBOTEN = <span style={{ color: C.terraGlow }}>FEHLER</span>
      </div>
    </AbsoluteFill>
  );
};

// Beat 7: Shadow-AI am Privathandy (filmisch Szene 2 mit Terracotta-Alert)
const Beat7ShadowAI: React.FC<{ dur: number }> = ({ dur }) => (
  <AbsoluteFill>
    <CinematicStage src="visuals/ep02_bussgeld/scene2_office_night.jpg" zoomFrom={1.08} zoomTo={1.18} durationFrames={dur} tint="rgba(200,83,26,0.16)" />
    <AbsoluteFill style={{ justifyContent: "center", alignItems: "center", paddingBottom: 320 }}>
      <div
        style={{
          padding: "16px 34px",
          borderRadius: 14,
          backgroundColor: "rgba(10,18,12,0.84)",
          border: `2px solid ${C.terraGlow}`,
          fontFamily: "DM Sans, sans-serif",
          fontWeight: 900,
          fontSize: 42,
          color: C.paper,
        }}
      >
        ✕ SHADOW-KI AM PRIVATHANDY
      </div>
    </AbsoluteFill>
  </AbsoluteFill>
);

// Beat 8: Echte Lösung — Lokaler deutscher Server (brandneue Szene 4 Nano Banana!)
const Beat8LocalBox: React.FC<{ dur: number }> = ({ dur }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const pop = spring({ frame, fps, config: { damping: 13, stiffness: 240 } });
  return (
    <AbsoluteFill>
      <CinematicStage src="visuals/ep02_bussgeld/scene4_local_fortress.jpg" zoomFrom={1.02} zoomTo={1.1} durationFrames={dur} />
      <div
        style={{
          position: "absolute",
          top: 295,
          width: "100%",
          display: "flex",
          justifyContent: "center",
          transform: `scale(${0.92 + pop * 0.08})`,
        }}
      >
        <div
          style={{
            padding: "14px 36px",
            borderRadius: 14,
            backgroundColor: "rgba(22,41,26,0.92)",
            border: `2px solid ${C.ok}`,
            fontFamily: "DM Sans, sans-serif",
            fontWeight: 900,
            fontSize: 36,
            color: C.paper,
          }}
        >
          ✓ DEUTSCHER SERVER · 100 % DSGVO
        </div>
      </div>
    </AbsoluteFill>
  );
};

// Beat 9: Share-Moment
const Beat9Share: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const fly = spring({ frame, fps, config: { damping: 14, stiffness: 180 } });
  return (
    <AbsoluteFill style={{ backgroundColor: C.obsidian, justifyContent: "center", alignItems: "center", paddingBottom: 320 }}>
      <svg
        width="200"
        height="200"
        viewBox="0 0 24 24"
        style={{
          transform: `translate(${interpolate(fly, [0, 1], [-120, 16])}px, ${interpolate(fly, [0, 1], [70, -10])}px) rotate(-8deg)`,
          filter: "drop-shadow(0 0 28px rgba(232,118,58,0.65))",
        }}
      >
        <path d="M22 2L11 13M22 2L15 22L11 13M22 2L2 9L11 13" fill="none" stroke={C.terraGlow} strokeWidth="2.2" strokeLinecap="round" strokeLinejoin="round" />
      </svg>
      <div style={{ marginTop: 28, fontFamily: "DM Sans, sans-serif", fontWeight: 900, fontSize: 64, color: C.paper }}>
        JETZT <span style={{ color: C.terraGlow }}>WEITERSCHICKEN</span>
      </div>
    </AbsoluteFill>
  );
};

// Beat 10: CTA mit großem transparentem Logo (null Text-Dopplung, hoch über Safe Zone!)
const Beat10Cta: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const pop = spring({ frame, fps, config: { damping: 12, stiffness: 240 } });
  return (
    <AbsoluteFill style={{ backgroundColor: C.obsidian, justifyContent: "center", alignItems: "center", paddingBottom: 460 }}>
      <Img
        src={staticFile("visuals/logo_dark_transparent.png")}
        style={{
          height: 190,
          marginBottom: 40,
          transform: `scale(${0.88 + pop * 0.12})`,
          filter: "drop-shadow(0 12px 32px rgba(0,0,0,0.65))",
        }}
      />
      <div
        style={{
          padding: "20px 48px",
          borderRadius: 20,
          backgroundColor: C.forest,
          border: `2.5px solid ${C.terra}`,
          fontFamily: "DM Sans, sans-serif",
          fontWeight: 900,
          fontSize: 62,
          color: C.paper,
        }}
      >
        JA ODER <span style={{ color: C.terraGlow }}>NEIN?</span>
      </div>
    </AbsoluteFill>
  );
};

export const ConradKiV6Bussgeld: React.FC<{ timeline: V5Timeline }> = ({ timeline }) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const t = frame / fps;
  const progress = frame / Math.max(1, durationInFrames);

  const allChunks = timeline.beats.flatMap((b) => b.chunks);
  const activeChunk = allChunks.find((c) => t >= c.start && t < c.end);
  const chunkFrame = activeChunk ? Math.max(0, Math.round((t - activeChunk.start) * fps)) : 0;
  const chunkPop = spring({ frame: chunkFrame, fps, config: { damping: 13, stiffness: 320 } });

  const byId = (id: string) => timeline.beats.find((b) => b.id === id);
  const b4 = byId("b4_law_fact");
  const b6 = byId("b6_rehook_flash");
  const b8 = byId("b8_local_box");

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
          {beat.id === "b1_hook_fine" && <Beat1HookFine dur={beat.durationFrames} />}
          {beat.id === "b2_office_night" && <Beat2OfficeNight dur={beat.durationFrames} />}
          {beat.id === "b3_example" && <Beat3Example dur={beat.durationFrames} />}
          {beat.id === "b4_law_fact" && <Beat4LawFact dur={beat.durationFrames} />}
          {beat.id === "b5_blindspot" && <Beat5Blindspot />}
          {beat.id === "b6_rehook_flash" && <Beat6RehookFlash />}
          {beat.id === "b7_shadow_ai" && <Beat7ShadowAI dur={beat.durationFrames} />}
          {beat.id === "b8_local_box" && <Beat8LocalBox dur={beat.durationFrames} />}
          {beat.id === "b9_share" && <Beat9Share />}
          {beat.id === "b10_cta" && <Beat10Cta />}
        </Sequence>
      ))}

      {/* Untertitel sauber bei bottom: 750px mit weicher Dark-Scrim-Pill (100% Kontrast auch über hellem Brief!) */}
      {activeChunk && (
        <div
          style={{
            position: "absolute",
            bottom: 750,
            left: 64,
            right: 144,
            display: "flex",
            justifyContent: "center",
            transform: `translateY(${(1 - chunkPop) * 12}px) scale(${0.93 + chunkPop * 0.07})`,
          }}
        >
          <div
            style={{
              display: "inline-flex",
              flexWrap: "wrap",
              justifyContent: "center",
              gap: "4px 15px",
              padding: "12px 28px",
              borderRadius: 16,
              backgroundColor: "rgba(10, 18, 12, 0.76)",
              boxShadow: "0 12px 32px rgba(0, 0, 0, 0.48)",
              fontFamily: "DM Sans, sans-serif",
              fontWeight: 800,
              fontSize: 54,
              lineHeight: 1.12,
              letterSpacing: "-0.02em",
            }}
          >
            {activeChunk.text.split(" ").map((w, i) => {
              const isHi = activeChunk.highlight.toLowerCase().includes(w.toLowerCase().replace(/[!?.,€]/g, ""));
              return (
                <span key={i} style={{ color: isHi ? C.terraGlow : C.paper, fontWeight: isHi ? 900 : 800 }}>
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
            top: 175,
            left: "50%",
            transform: "translateX(-50%)",
            height: 92,
            opacity: 0.92,
          }}
        />
      )}
    </AbsoluteFill>
  );
};
