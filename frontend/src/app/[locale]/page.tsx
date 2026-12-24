// The home page. It only says welcome until the search box arrives (FIND-4).

import { getTranslations } from "next-intl/server";
import { brandName } from "@/lib/brand";

export default async function HomePage() {
  const t = await getTranslations("home");
  return (
    <main>
      <p>{brandName}</p>
      <h1>{t("welcome")}</h1>
      <p>{t("soon")}</p>
    </main>
  );
}
