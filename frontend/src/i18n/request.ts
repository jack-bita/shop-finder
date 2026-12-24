// Gives next-intl the language and the word book of the page being built.

import { hasLocale } from "next-intl";
import { getRequestConfig } from "next-intl/server";
import { notFound } from "next/navigation";
import { locale as localeInAddress } from "next/root-params";
import { routing } from "./routing";

export default getRequestConfig(async (asked) => {
  // `asked` is set when code wants one particular language, whatever the page is in.
  const locale = asked.locale ?? (await localeInAddress());
  if (!hasLocale(routing.locales, locale)) notFound();

  const book = await import(`../../messages/${locale}.json`);
  return {
    locale,
    messages: book.default,
    // Said out loud, or the pages take the time zone of the machine that builds them. A server's clock
    // is often set to UTC, three hours behind Tanzania.
    timeZone: "Africa/Dar_es_Salaam",
  };
});
