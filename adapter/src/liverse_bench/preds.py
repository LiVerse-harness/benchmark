"""SWE-bench Live/Lite preds.jsonl validation (submission gate).
Row: {"instance_id": str, "model_name_or_path": str, "model_patch": str}
Empty patch = declared no-patch (counts, never hidden). Duplicates = error."""
import json
from pathlib import Path

def validate_preds(path, expected_ids=None):
    rows, seen, errors, empty = [], set(), [], 0
    for i, line in enumerate(Path(path).read_text().splitlines(), 1):
        if not line.strip(): continue
        try: row = json.loads(line)
        except Exception as e: errors.append(f"line {i}: bad json {e}"); continue
        for k in ("instance_id", "model_name_or_path", "model_patch"):
            if k not in row: errors.append(f"line {i}: missing {k}")
        iid = row.get("instance_id")
        if iid in seen: errors.append(f"line {i}: duplicate {iid}")
        seen.add(iid)
        if not (row.get("model_patch") or "").strip(): empty += 1
        rows.append(row)
    if expected_ids is not None:
        missing = sorted(set(expected_ids) - seen)
        extra = sorted(seen - set(expected_ids))
        if missing: errors.append(f"missing {len(missing)} ids e.g. {missing[:3]}")
        if extra: errors.append(f"extra {len(extra)} ids e.g. {extra[:3]}")
    return {"rows": len(rows), "empty_patch": empty, "errors": errors,
            "valid": not errors and len(rows) > 0}
