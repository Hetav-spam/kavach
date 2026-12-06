// The original Vaqard logo (scale-armour shield + Inter SemiBold wordmark) from the brand kit:
// /mnt/project-files/kavach/design/kavach-logo-kit.zip → svg/. Do not redraw or recolour it.
import markUrl from "../assets/brand/vaqard-mark.svg";
import wordmarkDarkUrl from "../assets/brand/vaqard-wordmark.svg";
import wordmarkWhiteUrl from "../assets/brand/vaqard-wordmark-white.svg";
import stackedUrl from "../assets/brand/vaqard-stacked.svg";
import stackedOnDarkUrl from "../assets/brand/vaqard-stacked-on-dark.svg";

const MARK_RATIO = 409 / 439; // width / height of the mark's viewBox
const STACKED_RATIO = 739 / 669;

export function ShieldIcon({ size = 28 }: { size?: number }) {
  return <img src={markUrl} width={Math.round(size * MARK_RATIO)} height={size} alt="" aria-hidden="true" />;
}

/**
 * Horizontal lockup with the kit's proportions: wordmark 0.595× and gap 0.374× the mark's height.
 * Without `onDark` the wordmark follows the colour theme (navy text in light, white in dark).
 */
export function Wordmark({ size = 28, onDark }: { size?: number; onDark?: boolean }) {
  const h = Math.round(size * 0.595);
  return (
    <span className="wordmark" style={{ gap: Math.round(size * 0.374) }} role="img" aria-label="Vaqard">
      <ShieldIcon size={size} />
      {onDark === undefined ? (
        <span>
          <img className="light-only" src={wordmarkDarkUrl} height={h} alt="" aria-hidden="true" />
          <img className="dark-only" src={wordmarkWhiteUrl} height={h} alt="" aria-hidden="true" />
        </span>
      ) : (
        <span>
          <img src={onDark ? wordmarkWhiteUrl : wordmarkDarkUrl} height={h} alt="" aria-hidden="true" />
        </span>
      )}
    </span>
  );
}

/** Stacked lockup (sign-in and setup), following the colour theme. */
export function StackedLogo({ height = 96 }: { height?: number }) {
  const w = Math.round(height * STACKED_RATIO);
  return (
    <span role="img" aria-label="Vaqard">
      <img className="light-only" src={stackedUrl} width={w} height={height} alt="" aria-hidden="true" />
      <img className="dark-only" src={stackedOnDarkUrl} width={w} height={height} alt="" aria-hidden="true" />
    </span>
  );
}
