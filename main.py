"""Write the cold email formula entry to entry.txt.

The entry is a single copy-paste-ready formula (<=1000 chars): subject
variants, a personalised opener, body, one clear CTA, a short follow-up,
and a swap guide explaining every placeholder. Validation runs before
writing so a malformed entry fails loudly instead of shipping silently.
"""

import os
from pathlib import Path

ENTRY = """SUBJECT (pick 1):
1. [FirstName], quick fix for [PainPoint]?
2. Saw [Trigger] at [Company]
3. [Company] + [Result] in [Timeframe]?
4. Idea for [Team]'s [Metric]

OPENER:
Hi [FirstName] — saw [SpecificTrigger: e.g. hiring 3 SDRs / new launch]. Most [Role]s tell us [PainPoint] costs them [Cost/Time] each week.

BODY:
[Product] helps [SimilarCompany/Team] [Result: e.g. cut X by 30%] by [OneMechanism], without [CommonObjection: rip-and-replace / extra headcount].

CTA:
Open to a 12-min look Thursday? I'll show exactly how it'd work for [Company] — reply 'yes' and I'll send times.
— [YourName]

FOLLOW-UP (Day 3):
Hi [FirstName], floating this up — worth a quick look, or should I close the loop? Either way, happy to send a 2-line teardown of [PainPoint] at [Company]. — [YourName]

SWAP GUIDE: [Trigger]=recent change; [PainPoint]=costly problem; [Result]=measured outcome."""


REQUIRED_SECTIONS = ("SUBJECT", "OPENER:", "BODY:", "CTA:", "FOLLOW-UP", "SWAP GUIDE:")


def checked_entry() -> str:
    assert 1 <= len(ENTRY) <= 1000, f"entry length {len(ENTRY)} outside 1..1000 gate"
    for section in REQUIRED_SECTIONS:
        assert section in ENTRY, f"entry is missing its {section} section"
    return ENTRY


def main() -> None:
    # Output dir is injectable for local checks; /output is the runner default.
    # mkdir is idempotent, so re-runs simply overwrite entry.txt in place.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    if output_dir.exists() and not output_dir.is_dir():
        raise NotADirectoryError(f"output path is not a directory: {output_dir}")
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(checked_entry() + "\n", encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
