// Tells TypeScript our languages and keys, so a misspelled key fails `pnpm typecheck`.

import type sw from "../../messages/sw.json";
import type { routing } from "./routing";

declare module "next-intl" {
  interface AppConfig {
    Locale: (typeof routing.locales)[number];
    // Swahili is the first book. A test keeps the English one equal to it (messages.test.ts).
    Messages: typeof sw;
  }
}
