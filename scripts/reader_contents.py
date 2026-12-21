"""Refresh docs/CONTENTS.md from the released PDF; do not compile or publish."""

from pathlib import Path
import hashlib
import json
import re
import unicodedata

import fitz  # PyMuPDF

ROOT = Path(__file__).resolve().parents[1]
READER = "https://chouyuanjue.github.io/inm-3d-book/"
NOTES = "https://www.runnelzhang.com/notes"
ROMAN = "I II III IV V VI VII VIII IX X XI XII XIII".split()


def main():
    manifest = json.loads((ROOT / "inm-release.json").read_text(encoding="utf-8"))
    pdf = ROOT / "inm.pdf"
    if hashlib.sha256(pdf.read_bytes()).hexdigest() != manifest["pdf_sha256"]:
        raise ValueError("PDF and edition manifest differ")
    groups = []
    with fitz.open(pdf) as book:
        for level, label, page in book.get_toc():
            if level == 1 and label not in {"Contents", "Preface"}:
                groups.append((label, page, []))
            elif level == 2 and re.fullmatch(r"N-\d{8}", label):
                if not groups:
                    raise ValueError(f"Note outside a part: {label}")
                leaf = book[page - 1]
                title, sep, _ = leaf.get_text().partition(label)
                if not sep:
                    raise ValueError(f"Missing chapter identifier on page {page}")
                title = unicodedata.normalize("NFKC", " ".join(title.split()))
                # Restore the superscripts dropped by plain-text PDF extraction.
                title = title.replace("Geometry of Lp", "Geometry of Lᵖ")
                title = title.replace("Language in Rn:", "Language in ℝⁿ:")
                groups[-1][2].append((label, page, leaf.get_label(), title))
    ids = [row[0] for group in groups for row in group[2]]
    expected = {row["id"] for row in manifest["notes"]}
    if set(ids) != expected or len(ids) != len(expected):
        raise ValueError("Chapter bookmarks do not match the released notes")
    lines = [
        "# Contents · Informal Notes on Mathematics", "",
        "[Back to the book](../README.md) · [Browse by date](https://www.runnelzhang.com/library/notes) · [Read the full PDF](https://www.runnelzhang.com/notes/inm.pdf)", "",
        f"{len(ids)} dated notes in {len(groups)} parts, in the order of the bound edition. Select a **title** for the standalone PDF, a **folio** to open that leaf in the 3D reader, or **TeX** for the source. Folios are the page numbers printed in this edition.", "",
    ]
    for i, (name, page, rows) in enumerate(groups):
        numeral = ROMAN[i] if i < len(ROMAN) else str(i+1)
        lines.append(f"- [{numeral}. {name}](#part-{i+1})")
    for i, (name, page, rows) in enumerate(groups):
        numeral = ROMAN[i] if i < len(ROMAN) else str(i+1)
        lines.extend(["", f'<a id="part-{i+1}"></a>', "", f"## {numeral}. {name}", "",
                      "| Note | Standalone PDF | Folio | Source |",
                      "| --- | --- | ---: | --- |"])
        for key, page, folio, title in rows:
            if not (ROOT / "tex/notes" / f"{key}.tex").is_file():
                raise FileNotFoundError(key)
            safe = title.replace("|", "&#124;").replace("[", "\\[").replace("]", "\\]")
            lines.append(f"| {key} | [{safe}]({NOTES}/{key[2:6]}/{key}.pdf) | [{folio}]({READER}#p={page}) | [TeX](../tex/notes/{key}.tex) |")
    (ROOT / "docs/CONTENTS.md").write_text("\n".join(lines)+"\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
