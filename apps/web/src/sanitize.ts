/**
 * Defence in depth for search snippets. The API promises only <mark> tags with all other text escaped;
 * we still keep only bare <mark> / </mark> tokens, drop every other tag and escape any stray "<".
 */
export function sanitizeSnippet(html: string): string {
  return html
    .split(/(<\/?mark>)/i)
    .map((part, i) => (i % 2 === 1 ? part.toLowerCase() : part.replace(/<[^>]*>/g, "").replace(/</g, "&lt;")))
    .join("");
}
