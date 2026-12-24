// vitest.config.ts: how the tests run. They sit next to the code they test.

import { defineConfig } from "vitest/config";

export default defineConfig({
  // The short paths of tsconfig.json (@/, @shared/) work in tests too.
  resolve: { tsconfigPaths: true },
  test: {
    include: ["src/**/*.test.{ts,tsx}"],
    // next-intl imports parts of Next.js in a way that only a bundler understands.
    server: { deps: { inline: ["next-intl"] } },
  },
});
