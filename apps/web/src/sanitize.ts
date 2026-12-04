/**
 * Defence in depth for search snippets. The API promises only <mark> tags with all other text escaped;
 * we still keep only bare <mark> / </mark> tokens, drop every other complete tag and escape any stray "<".
 */
export function sanitizeSnippet(html: string): string {
  return html
    .split(/(<\/?mark>)/i)
    .map((part, i) => (i % 2 === 1 ? part.toLowerCase() : stripTags(part)))
    .join("");
}

/** One pass, no regex: text between "<" and the next ">" is dropped; a "<" with no closing ">" becomes "&lt;". */
function stripTags(text: string): string {
  let out = "";
  for (let i = 0; i < text.length; i++) {
    if (text[i] !== "<") {
      out += text[i];
      continue;
    }
    const end = text.indexOf(">", i);
    if (end === -1) out += "&lt;";
    else i = end;
  }
  return out;
}
