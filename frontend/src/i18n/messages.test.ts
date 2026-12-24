// The two word books must match: a key missing from one shows a farmer a code instead of a sentence.

import { expect, test } from "vitest";
import en from "../../messages/en.json";
import sw from "../../messages/sw.json";

type Book = { [key: string]: string | Book };

/** Every text with its full key: { home: { welcome: "Karibu" } } gives [["home.welcome", "Karibu"]]. */
function texts(book: Book, path = ""): [key: string, text: string][] {
  return Object.entries(book).flatMap(([key, value]): [string, string][] =>
    typeof value === "string" ? [[path + key, value]] : texts(value, `${path}${key}.`),
  );
}

const keys = (book: Book) => texts(book).map(([key]) => key);

test("both word books hold the same keys", () => {
  expect(keys(en).sort()).toEqual(keys(sw).sort());
});

test("no text is empty", () => {
  const empty = [...texts(sw), ...texts(en)].filter(([, text]) => text.trim() === "");
  expect(empty).toEqual([]);
});
