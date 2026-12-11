"""Report generator: drafts findings for human review before submission."""
from pathlib import Path
import json

TEMPLATE = """# Finding: {title}

## Affected Asset
{asset}

## Summary
{summary}

## Reproduction Steps
{steps}

## Security & Business Impact
{impact}

## Evidence
{evidence}

---
NOTE: Draft only. Human must verify before submission.
"""

class ReportGenerator:
    def __init__(self, out_dir):
        self.out_dir = Path(out_dir)
        self.out_dir.mkdir(parents=True, exist_ok=True)

    def draft(self, finding):
        title = finding.get("type", "finding")
        content = TEMPLATE.format(
            title=title,
            asset=finding.get("source", finding.get("url", "n/a")),
            summary=finding.get("label", ""),
            steps=finding.get("repro", "1. TBD\n2. TBD"),
            impact=finding.get("impact", "TBD"),
            evidence=finding.get("evidence", "n/a"),
        )
        path = self.out_dir / f"{title}_{finding.get('id','x')}.md"
        path.write_text(content)
        return str(path)
