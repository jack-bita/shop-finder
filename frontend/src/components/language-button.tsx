// The button that opens the same page in the other language and remembers the choice (R29).
// It is a real link, so it works before the scripts have loaded.
"use client";

import { useLocale } from "next-intl";
import Link from "next/link";
import { useSearchParams } from "next/navigation";
import { Suspense } from "react";
import { getPathname, usePathname } from "@/i18n/navigation";
import { rememberLanguage } from "@/i18n/remembered-language";

/** Both texts are in the other language: the person who needs the button can't read this one. */
type Words = { label: string; short: string };

export function LanguageButton(words: Words) {
  // A page built ahead of time doesn't know what follows the ? in the address. Until the phone does,
  // the button opens the page without it.
  return (
    <Suspense fallback={<LanguageLink {...words} query="" />}>
      <LanguageLinkWithQuery {...words} />
    </Suspense>
  );
}

function LanguageLinkWithQuery(words: Words) {
  return <LanguageLink {...words} query={useSearchParams().toString()} />;
}

function LanguageLink({ label, short, query }: Words & { query: string }) {
  const other = useLocale() === "sw" ? "en" : "sw";
  const page = getPathname({ href: usePathname(), locale: other });
  return (
    <Link
      href={query ? `${page}?${query}` : page}
      hrefLang={other}
      lang={other}
      aria-label={label}
      onClick={() => rememberLanguage(other)}
      // Most visitors never switch: don't spend their data on the other page in advance.
      prefetch={false}
      className="grid min-h-touch min-w-touch place-items-center rounded-small border-2 border-current px-3 text-sm font-bold"
    >
      {short}
    </Link>
  );
}
