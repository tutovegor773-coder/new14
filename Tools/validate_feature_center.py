#!/usr/bin/env python3
from pathlib import Path
import re

source = Path("App/FeatureCenter150.swift").read_text(encoding="utf-8")
block = source.split("static let groups:", 1)[1].split("static let all:", 1)[0]
titles = re.findall(r'^\s+"([^"]+)"\s*,?\s*$', block, flags=re.MULTILINE)
if len(titles) != 150:
    raise SystemExit(f"Expected 150 feature titles, found {len(titles)}")
normalized = [re.sub(r"\s+", " ", title.strip().casefold()) for title in titles]
duplicates = sorted({title for title in normalized if normalized.count(title) > 1})
if duplicates:
    raise SystemExit("Duplicate feature titles: " + ", ".join(duplicates))
groups = re.findall(r'^\s+\("[^"]+",\s*"[^"]+",\s*\[$', block, flags=re.MULTILINE)
if len(groups) != 10:
    raise SystemExit(f"Expected 10 feature categories, found {len(groups)}")
print(f"Feature catalog OK: {len(titles)} unique tools in {len(groups)} categories")
