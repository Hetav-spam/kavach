// The original Kavach logo (scale-armour shield + Inter SemiBold wordmark) from the brand kit:
// /mnt/project-files/kavach/design/kavach-logo-kit.zip → svg/. Do not redraw or recolour it.
import markUrl from "../assets/brand/kavach-mark.svg";
import wordmarkDarkUrl from "../assets/brand/kavach-wordmark.svg";
import wordmarkWhiteUrl from "../assets/brand/kavach-wordmark-white.svg";

const MARK_RATIO = 409 / 439; // width / height of the mark's viewBox

export function ShieldIcon({ size = 28 }: { size?: number }) {
  return <img src={markUrl} width={Math.round(size * MARK_RATIO)} height={size} alt="" aria-hidden="true" />;
}

/** Horizontal lockup with the kit's proportions: wordmark 0.595× and gap 0.374× the mark's height. */
export function Wordmark({ size = 28, onDark = true }: { size?: number; onDark?: boolean }) {
  return (
    <span className="wordmark" style={{ gap: Math.round(size * 0.374) }} role="img" aria-label="Kavach">
      <ShieldIcon size={size} />
      <span>
        <img src={onDark ? wordmarkWhiteUrl : wordmarkDarkUrl} height={Math.round(size * 0.595)} alt="" aria-hidden="true" />
      </span>
    </span>
  );
}
