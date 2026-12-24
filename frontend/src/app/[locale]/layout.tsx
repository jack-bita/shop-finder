// The frame around every page: the language, the browser tab's title and the <body>.

import type { Metadata } from "next";
import { getLocale, getTranslations } from "next-intl/server";
import { routing } from "@/i18n/routing";
import { brandName } from "@/lib/brand";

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
    <html lang={await getLocale()}>
      <body>{children}</body>
    </html>
  );
}
