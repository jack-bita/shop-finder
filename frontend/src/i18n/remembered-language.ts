// The language a visitor chose with the button (R29). The button saves it, the proxy reads it.
// It holds only "sw" or "en", and says nothing about who the visitor is.

import type { Locale } from "next-intl";

export const LANGUAGE_COOKIE = "language";
const ONE_YEAR_IN_SECONDS = 60 * 60 * 24 * 365;

/** Saves the choice on this phone. Only for the browser. */
export function rememberLanguage(locale: Locale) {
  document.cookie = `${LANGUAGE_COOKIE}=${locale}; path=/; max-age=${ONE_YEAR_IN_SECONDS}; samesite=lax`;
}
