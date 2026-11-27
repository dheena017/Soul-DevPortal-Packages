export type { PackageMeta } from '../../internal/core';

export type ElementType =
  | 'scene_heading'
  | 'action'
  | 'character'
  | 'dialogue'
  | 'parenthetical'
  | 'transition';

export interface ScriptElement {
  type: ElementType;
  text: string;
  line_number: number;
}

export interface ParsedScreenplay {
  title: string | null;
  elements: ScriptElement[];
  scene_count: number;
  character_names: string[];
  estimated_minutes: number;
}

export interface ShotItem {
  scene_number: number;
  slugline: string;
  int_ext: string;
  location: string;
  time_of_day: string;
  characters: string[];
  suggested_shot: string;
  action_summary: string;
}
