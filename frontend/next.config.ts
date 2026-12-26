// next.config.ts: how Next.js builds the site (ADR-0003).

import path from "node:path";
import type { NextConfig } from "next";
import createNextIntlPlugin from "next-intl/plugin";

// The top of the repo. shared/brand.json sits there, outside frontend/, and Next.js reads and packs
// only files below this folder. So the built server lands in .next/standalone/frontend/server.js.
const repoRoot = path.join(import.meta.dirname, "..");

const nextConfig: NextConfig = {
  // A folder with the server and only the packages it uses: a small image for the small server.
  output: "standalone",
  outputFileTracingRoot: repoRoot,
  turbopack: { root: repoRoot },
  // `next dev` would write frontend/AGENTS.md, with orders for AI tools. This repo's rules are in CLAUDE.md.
  agentRules: false,
  experimental: { agentUpgrade: false },
  // Strangers don't need to know what the server runs on.
  poweredByHeader: false,
};

// Connects src/i18n/request.ts: which language a page is in, and its word book.
export default createNextIntlPlugin()(nextConfig);
