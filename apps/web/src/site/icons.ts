// Inline SVG icons for the static site: the same lucide icons as the dashboard, rendered to markup at build time.
import { createElement, type ComponentType } from "react";
import { renderToStaticMarkup } from "react-dom/server";
import {
  ArrowRight, Check, ChevronDown, Globe, KeyRound, Laptop, Lock, Menu, ScrollText, Search, ShieldCheck, Smartphone,
  Stamp, Tags, Timer, Users, X,
} from "lucide-react";

const ICONS = {
  arrow: ArrowRight, check: Check, chevron: ChevronDown, globe: Globe, key: KeyRound, laptop: Laptop, lock: Lock,
  menu: Menu, scroll: ScrollText, search: Search, shield: ShieldCheck, phone: Smartphone, stamp: Stamp, tags: Tags,
  timer: Timer, users: Users, close: X,
} satisfies Record<string, ComponentType<{ size?: number; "aria-hidden"?: boolean }>>;

export type IconName = keyof typeof ICONS;

const cache = new Map<IconName, string>();

export function icon(name: IconName): string {
  let svg = cache.get(name);
  if (!svg) {
    svg = renderToStaticMarkup(createElement(ICONS[name], { size: 20, "aria-hidden": true }));
    cache.set(name, svg);
  }
  return svg;
}
