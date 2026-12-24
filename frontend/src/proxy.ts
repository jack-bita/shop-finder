// proxy.ts: runs before a page is chosen. It turns the address into a language: / is Swahili, /en is English.

import createProxy from "next-intl/middleware";
import { routing } from "./i18n/routing";

export default createProxy(routing);

export const config = {
  // Every address except Django's (Caddy sends those to it), Next.js's own files, and names with a dot, like icon.png.
  matcher: "/((?!(?:api|_allauth|admin|static|_next)(?:/|$)|.*\\..*).*)",
};
