/**
 * Defence in depth for search snippets. The API promises only <mark> tags with all other text escaped;
 * we still strip every tag that is not a bare <mark> or </mark> and escape any stray "<".
 */
export function sanitizeSnippet(html: string): string {
  return html
    .replace(/<(?!\/?mark>)[^>]*>/gi, "")
    .replace(/<(?!\/?mark>)/gi, "&lt;");
}
