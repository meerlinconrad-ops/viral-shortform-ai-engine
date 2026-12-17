import { staticFile } from "remotion";

export const CI = {
  // Exaktes Conrad KI Design System (2026 Relaunch)
  bgLight: "#fbfaf8",
  bgSubtle: "#f4f1ea",
  bgCard: "#ffffff",
  bgDark: "#16291a",       // Deep Forest Dark Canvas
  bgDarkCard: "rgba(251, 250, 248, 0.06)",
  ink: "#12110e",
  inkSecondary: "#4a463e",
  inkMuted: "#747065",
  inkLight: "#fbfaf8",
  inkLightMuted: "#c8d6ca",
  forest: "#1e3822",
  forestLight: "#2c4e32",
  forestSoft: "rgba(30, 56, 34, 0.09)",
  orange: "#c8531a",
  orangeGlow: "rgba(200, 83, 26, 0.22)",
  orangeSoft: "rgba(200, 83, 26, 0.12)",
  borderLight: "rgba(18, 17, 14, 0.10)",
  borderDark: "rgba(251, 250, 248, 0.14)",
  fontSerif: "'Fraunces', Georgia, serif",
  fontSans: "'DM Sans', -apple-system, BlinkMacSystemFont, sans-serif",
  fontMono: "ui-monospace, SFMono-Regular, Menlo, Monaco, monospace",
} as const;

export const FONT_FACE_CSS = `
@font-face {
  font-family: 'Fraunces';
  font-style: normal;
  font-weight: 400 700;
  src: url('${staticFile("fonts/font-6.woff2")}') format('woff2');
}
@font-face {
  font-family: 'Fraunces';
  font-style: italic;
  font-weight: 400;
  src: url('${staticFile("fonts/font-5.woff2")}') format('woff2');
}
@font-face {
  font-family: 'DM Sans';
  font-style: normal;
  font-weight: 300 700;
  src: url('${staticFile("fonts/font-0.woff2")}') format('woff2');
}
`;
