// The site's name isn't final, so the code reads it from shared/brand.json and never types it (CLAUDE.md).

import { expect, test, vi } from "vitest";

// With the name typed into the code, a test against the real file would still pass. This one would not.
vi.mock("@shared/brand.json", () => ({ default: { name: "Another name" } }));

test("the name follows a change in the shared file", async () => {
  const { brandName } = await import("./brand");
  expect(brandName).toBe("Another name");
});
