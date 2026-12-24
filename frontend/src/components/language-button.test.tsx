// @vitest-environment jsdom
// The language button: the same page in the other language, and a choice that is remembered (R29).

import { cleanup, fireEvent, render, screen } from "@testing-library/react";
import { NextIntlClientProvider } from "next-intl";
import { afterEach, expect, test, vi } from "vitest";
import type { Locale } from "next-intl";
import en from "../../messages/en.json";
import sw from "../../messages/sw.json";
import { LanguageButton } from "./language-button";

// The test browser. Vitest puts it here; this is the part we use.
declare const jsdom: { cookieJar: { getCookiesSync(url: string): object[] } };

// The address the visitor is at. The real hooks need a running Next.js.
const address = vi.hoisted(() => ({ path: "/", query: "" }));
vi.mock("next/navigation", async (original) => ({
  ...(await original<typeof import("next/navigation")>()),
  usePathname: () => address.path,
  useSearchParams: () => new URLSearchParams(address.query),
}));

function buttonAt(locale: Locale, path: string, query = "") {
  Object.assign(address, { path, query });
  const words = { sw, en }[locale].language;
  render(
    <NextIntlClientProvider locale={locale} messages={null}>
      <LanguageButton label={words.switch} short={words.short} />
    </NextIntlClientProvider>,
  );
  return screen.getByRole("link", { name: words.switch });
}

afterEach(() => {
  cleanup();
  document.cookie = "language=; path=/; max-age=0";
});

test("the language button keeps the page", () => {
  expect(buttonAt("sw", "/product/dap", "km=25&view=map").getAttribute("href")).toBe("/en/product/dap?km=25&view=map");
  cleanup();
  expect(buttonAt("en", "/en/product/dap", "km=25").getAttribute("href")).toBe("/product/dap?km=25");
  cleanup();
  expect(buttonAt("sw", "/").getAttribute("href")).toBe("/en");
  cleanup();
  expect(buttonAt("en", "/en").getAttribute("href")).toBe("/");
});

test("a tap saves the choice for the whole site, for a year, and only a tap", () => {
  // Not at /: a cookie saved without its path would work there, and be missing on every other page.
  history.pushState(null, "", "/product/dap");
  const button = buttonAt("sw", "/product/dap");
  expect(document.cookie).toBe("");
  // The test browser can't open another page.
  button.addEventListener("click", (tap) => tap.preventDefault());
  fireEvent.click(button);
  // document.cookie shows only the name and the value, so ask the test browser's own cookie store.
  const [saved] = jsdom.cookieJar.getCookiesSync(location.origin);
  expect(saved).toMatchObject({ key: "language", value: "en", path: "/", maxAge: 365 * 24 * 60 * 60 });
});
