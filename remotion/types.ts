export interface WordTiming {
  word: string;
  start: number;
  end: number;
}

export interface SceneData {
  id: string;
  type:
    | "cinema_image"
    | "chat_trap"
    | "data_leak"
    | "alert_stamp"
    | "step_click"
    | "toggle_switch"
    | "shield_check"
    | "rewind_block"
    | "live_pipeline"
    | "cta_split"
    | "money_burn"
    | "speed_gauge"
    | "cta_minimal";
  imageFile?: string;
  zoomDir?: "in" | "out";
  variant?: string;
  dark?: boolean;
  punchTop?: string;
  punchMain?: string;
  punchAccent?: string;
  metricValue?: number;
  metricPrefix?: string;
  metricSuffix?: string;
  metricUnit?: string;
  beforeValue?: string;
  afterValue?: string;
  nodes?: string[];
  keyword?: string;
  url?: string;
  voiceover: string;
  startSec: number;
  durationSec: number;
  startFrame: number;
  durationFrames: number;
  words: WordTiming[];
}

export interface EpisodeTimeline {
  id: string;
  series: string;
  title: string;
  fps: number;
  width: number;
  height: number;
  totalFrames: number;
  totalDurationSec: number;
  audioFile: string;
  scenes: SceneData[];
}
