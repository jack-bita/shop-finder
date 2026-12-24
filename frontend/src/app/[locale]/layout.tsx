// The frame around every page: the language, the font, the browser tab's title and the demo strip.

import "../globals.css";

import type { Metadata } from "next";
import { NextIntlClientProvider } from "next-intl";
import { getLocale, getTranslations } from "next-intl/server";
import localFont from "next/font/local";
import { DemoStrip } from "@/components/demo-strip";
import { routing } from "@/i18n/routing";
import { brandName } from "@/lib/brand";

// One file for every weight, served from our own address: no visitor's phone talks to Google.
// Until it arrives, the phone shows the text in its own font.
const lexend = localFont({
  src: "../fonts/lexend-latin.woff2",
  weight: "100 900",
  variable: "--font-lexend",
  fallback: ["system-ui", "sans-serif"],
});

// Both languages are built once, ahead of time, so a slow phone never waits for the server to think.
export function generateStaticParams() {
  return routing.locales.map((locale) => ({ locale }));
}

export async function generateMetadata(): Promise<Metadata> {
  const t = await getTranslations("home");
  return { title: brandName, description: t("soon") };
}

export default async function RootLayout({ children }: LayoutProps<"/[locale]">) {
  return (
    <html lang={await getLocale()} className={lexend.variable}>
      <body className="bg-bg text-ink md:bg-maize md:py-8">
        {/* On a wide screen the phone layout sits in a frame in the middle. The frame's own colour lies
            behind the page, or a thin light line shows in the round corners.
            Clip, not hidden: inside `hidden`, a bar can't stick to the bottom of the screen. */}
        <div className="mx-auto flex min-h-dvh max-w-phone flex-col md:min-h-[calc(100dvh-4rem)] md:overflow-clip md:rounded-frame md:bg-strong md:ring-8 md:ring-strong">
          <DemoStrip />
          <div className="flex flex-1 flex-col bg-bg">
            {/* Tells client components the language. Not the word book: the phone would download all of it. */}
            <NextIntlClientProvider messages={null}>{children}</NextIntlClientProvider>
          </div>
        </div>
      </body>
    </html>
  );
}
