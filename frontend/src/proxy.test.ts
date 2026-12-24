// Which language an address opens in (R29, ADR-0015).

import { getRewrittenUrl, unstable_doesMiddlewareMatch as proxyRunsOn } from "next/experimental/testing/server";
import { NextRequest } from "next/server";
import { expect, test } from "vitest";
import proxy, { config } from "./proxy";

const SITE = "https://site.example";
// What a phone set to English sends with every request.
const ENGLISH_PHONE = { "accept-language": "en-GB,en;q=0.9" };

/** The page Next.js shows for an address. */
function pageFor(path: string, headers: Record<string, string> = {}) {
  const response = proxy(new NextRequest(SITE + path, { headers }));
  expect(response.headers.get("location"), "no redirect").toBeNull();
  return (getRewrittenUrl(response) ?? SITE + path).replace(SITE, "");
}

test("r29 a first visit opens in Swahili, also on a phone set to English", () => {
  expect(pageFor("/")).toBe("/sw");
  expect(pageFor("/", ENGLISH_PHONE)).toBe("/sw");
});

test("a link keeps its language, whatever the phone is set to", () => {
  expect(pageFor("/product/dap?km=25", ENGLISH_PHONE)).toBe("/sw/product/dap?km=25");
  expect(pageFor("/en/product/dap?km=25", { "accept-language": "sw" })).toBe("/en/product/dap?km=25");
});

test("opening a link is not a choice: no cookie is set", () => {
  const response = proxy(new NextRequest(`${SITE}/en`));
  expect(response.headers.get("set-cookie")).toBeNull();
});

test("the addresses of Django and files are left alone", () => {
  const runs = (url: string) => proxyRunsOn({ config, nextConfig: {}, url });
  for (const url of [
    "/api/v1/health/",
    "/_allauth/browser/v1/",
    "/admin/",
    "/static/a.css",
    "/_next/static/a.js",
    "/icon.png",
  ])
    expect(runs(url), url).toBe(false);
  // Only whole names: a page may start with the same letters.
  for (const url of ["/", "/en", "/product/dap", "/administration"]) expect(runs(url), url).toBe(true);
});
