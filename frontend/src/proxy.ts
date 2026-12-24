// proxy.ts: runs before a page is chosen. It turns the address into a language: / is Swahili, /en is English.

import { hasLocale } from "next-intl";
import createProxy from "next-intl/middleware";
import { NextResponse, type NextRequest } from "next/server";
import { LANGUAGE_COOKIE } from "./i18n/remembered-language";
import { routing } from "./i18n/routing";

const languageFromAddress = createProxy(routing);

export default function proxy(request: NextRequest) {
  const remembered = request.cookies.get(LANGUAGE_COOKIE)?.value;
  if (
    // Only the front door. Any other link keeps the language it was shared in (ADR-0015).
    request.nextUrl.pathname === "/" &&
    hasLocale(routing.locales, remembered) &&
    remembered !== routing.defaultLocale &&
    // Only on arrival. On a slow phone, a tap on SW can come before the script that saves the choice,
    // and would lead straight back to English. A browser too old to send this header has only that problem.
    request.headers.get("sec-fetch-site") !== "same-origin"
  ) {
    const home = request.nextUrl.clone();
    home.pathname = `/${remembered}`;
    return NextResponse.redirect(home);
  }
  return languageFromAddress(request);
}

export const config = {
  // Every address except Django's (Caddy sends those to it), Next.js's own files, and names with a dot, like icon.png.
  matcher: "/((?!(?:api|_allauth|admin|static|_next)(?:/|$)|.*\\..*).*)",
};
