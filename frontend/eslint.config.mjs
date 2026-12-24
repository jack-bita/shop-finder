// eslint.config.mjs: the mistakes ESLint looks for. Layout is Prettier's job, not ESLint's.

import { defineConfig, globalIgnores } from "eslint/config";
import nextVitals from "eslint-config-next/core-web-vitals";
import nextTypescript from "eslint-config-next/typescript";

export default defineConfig([
  ...nextVitals,
  ...nextTypescript,
  // Files that tools write.
  globalIgnores([".next/**", "next-env.d.ts", "src/api/schema.d.ts"]),
  {
    rules: {
      // A forgotten console.log. It could also log something private (ADR-0013).
      "no-console": "error",
    },
  },
]);
