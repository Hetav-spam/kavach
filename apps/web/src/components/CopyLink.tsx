import { Link2 } from "lucide-react";
import { docLink } from "../router";
import { useToast } from "./Toast";

async function copyText(text: string): Promise<boolean> {
  try {
    await navigator.clipboard.writeText(text);
    return true;
  } catch {
    // Older browsers / plain-http hosts: fall back to a hidden textarea.
    const ta = document.createElement("textarea");
    ta.value = text;
    ta.setAttribute("readonly", "");
    ta.style.position = "fixed";
    ta.style.opacity = "0";
    document.body.appendChild(ta);
    ta.select();
    const ok = document.execCommand("copy");
    ta.remove();
    return ok;
  }
}

/** Copies the file link. Anyone can paste it, but the server only opens it for roles allowed to see the file. */
export function CopyLinkButton({ id, label = false }: { id: string; label?: boolean }) {
  const toast = useToast();
  const copy = async () => {
    const link = docLink(id);
    if (await copyText(link)) toast.success("File link copied. It opens only for people allowed to see this file.");
    else toast.error(`Copy this link: ${link}`);
  };
  return (
    <button className={label ? "btn" : "btn btn-sm btn-ghost"} onClick={copy} title="Copy file link">
      <Link2 size={label ? 16 : 15} />{label && " Copy link"}
    </button>
  );
}
