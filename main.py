import os
from pathlib import Path

ENTRY = (
    "Poire en Velours (inspired-by; public notes only, not proprietary): "
    "10.00g concentrate, 0.01g scale - TOP 22%: blackcurrant 1.20g, pear 1.00g; "
    "HEART 33%: iris 1.50g, jasmine 1.00g, orange blossom 0.80g; "
    "BASE 45%: praline 2.00g, vanilla 1.50g, patchouli 0.50g, tonka 0.50g (=100%). "
    "Arc: pear sparkle, iris powder, praline glow. "
    "In glass: base first, heart next, top last; stir, seal, macerate 48h dark. "
    "Dilute 1.50g concentrate + 8.50g perfumer's alcohol = 10.00g (15%); "
    "rest 14 days dark, shake daily days 1-3, then every 3 days; filter if cloudy. "
    "Safety: patch-test inner elbow 24h; stop if itching/red; never exceed 15% finished "
    "or supplier/IFRA maxima; avoid broken skin. "
    "Too sweet: next batch praline -0.30g, iris +0.20g, pear +0.10g; "
    "too sharp: blackcurrant -0.20g, vanilla +0.20g."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 800:
        raise ValueError(f"entry length {len(ENTRY)} outside 1-800")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be one line")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
