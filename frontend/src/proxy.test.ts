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

/** Where an address sends the visitor on to, or null when it opens itself. */
function sentTo(path: string, headers: Record<string, string>) {
  const place = proxy(new NextRequest(SITE + path, { headers })).headers.get("location");
  return place && place.replace(SITE, "");
}

test("r29 a return visit opens in the language chosen last", () => {
  expect(sentTo("/", { cookie: "language=en" })).toBe("/en");
  expect(sentTo("/?from=poster", { cookie: "language=en" })).toBe("/en?from=poster");
  expect(sentTo("/", { cookie: "language=sw" })).toBeNull();
  expect(sentTo("/", { cookie: "language=xx" })).toBeNull();
});

test("a shared link keeps its language, whatever was chosen", () => {
  expect(sentTo("/product/dap", { cookie: "language=en" })).toBeNull();
  expect(sentTo("/en/product/dap", { cookie: "language=sw" })).toBeNull();
});

test("a tap on SW works before the scripts have loaded", () => {
  // Without scripts the tap can't save the choice, so the cookie still says English.
  expect(sentTo("/", { cookie: "language=en", "sec-fetch-site": "same-origin" })).toBeNull();
  // From a link in WhatsApp, or typed into the browser.
  expect(sentTo("/", { cookie: "language=en", "sec-fetch-site": "cross-site" })).toBe("/en");
  expect(sentTo("/", { cookie: "language=en", "sec-fetch-site": "none" })).toBe("/en");
});
