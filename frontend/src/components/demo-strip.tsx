// The strip on top of every page: nobody may take an invented shop or price for a real one.

import { useTranslations } from "next-intl";

export function DemoStrip() {
  const t = useTranslations("demo");
  return <p className="bg-strong px-4 py-1.5 text-center text-small text-on-strong">{t("strip")}</p>;
}
