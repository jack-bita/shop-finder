// Addresses in both languages: next-intl adds or removes the /en for us.

import { createNavigation } from "next-intl/navigation";
import { routing } from "./routing";

export const { getPathname, usePathname } = createNavigation(routing);
