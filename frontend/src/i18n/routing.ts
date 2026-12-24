// The languages and their addresses (ADR-0015): Swahili at /, English at /en.

import { defineRouting } from "next-intl/routing";

export const routing = defineRouting({
  locales: ["sw", "en"],
  defaultLocale: "sw",
  // Swahili has no /sw in its address.
  localePrefix: "as-needed",
  // R29: the address decides the language. Left on, a phone set to English would open in English.
  localeDetection: false,
  // next-intl would save a language each time a page opens, so a friend's link would count as a choice.
  localeCookie: false,
});
