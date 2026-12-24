// The home page. It only says welcome until the search box arrives (FIND-4).

import { getTranslations } from "next-intl/server";
import { LanguageButton } from "@/components/language-button";
import { brandName } from "@/lib/brand";

export default async function HomePage() {
  const t = await getTranslations("home");
  const language = await getTranslations("language");
  return (
    <main className="flex flex-1 flex-col bg-maize text-on-maize">
      <div className="flex min-h-15 items-center justify-between gap-2 px-4 py-2">
        <p className="text-lg font-extrabold">{brandName}</p>
        <LanguageButton label={language("switch")} short={language("short")} />
      </div>
      <div className="grid gap-4 px-4 pt-14 pb-6 text-center">
        <h1 className="text-heading leading-tight font-extrabold text-balance">{t("welcome")}</h1>
        <p>{t("soon")}</p>
      </div>
    </main>
  );
}
