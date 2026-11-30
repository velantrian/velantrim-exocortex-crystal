from __future__ import annotations

import json
import re
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
MAIN = "b663aa8eeb78569337b2353f0462fe230ea913cf"
CI_RUN = 46235582855
PR_URL = "https://github.com/velantrian/velantrim-exocortex-crystal/pull/520"
PUBLICATION = {"source": "GITHUB_PULL_REQUEST", "pull_request": 520, "url": PR_URL}
LOCALES = ("ar", "de", "es", "fr", "hi", "it", "ja", "ru", "zh-CN")
MARKER = f"<!-- post-519-reconciliation: source=main@{MAIN}; state=IN_PROGRESS; native_review=NOT_PERFORMED -->"
LOCALE_FILES = (
    "README.md", "QUICKSTART.md", "STATUS.md", "IMPLEMENTATION_STATUS.md",
    "REVIEWER_GUIDE.md", "SAFETY_PRIVACY_AND_FAILURES.md", "ARCHITECTURE_OVERVIEW.md",
    "STORAGE_AND_AUTHORITY_BOUNDARIES.md", "GRANT_OVERVIEW.md", "GLOSSARY.md",
    "EXTENDED_REFERENCE_GUIDE.md",
)
LINK = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")


def collect_overlay_errors(root: Path = ROOT) -> list[str]:
    errors: list[str] = []
    try:
        data = json.loads((root / "docs/status/implementation-manifest.json").read_text(encoding="utf-8"))
        lifecycle = json.loads((root / "docs/status/current-lifecycle-overlay.json").read_text(encoding="utf-8"))
    except Exception as exc:
        return [f"manifest: cannot parse current reconciliation metadata: {exc}"]
    docs = data.get("documentation", {})
    overlay = docs.get("post_519_reconciliation", {})
    expected = {
        "source_main_sha": MAIN, "merged_pull_request": 519, "issue_504_state": "CLOSED",
        "exact_main_ci_run": CI_RUN, "exact_main_ci_checks": 9, "exact_main_ci_status": "SUCCESS",
        "documentation_review_status": "IN_PROGRESS", "publication": PUBLICATION,
        "supported_locales": list(LOCALES),
        "native_speaker_certification": False, "arabic_rtl_rendered": False,
        "historical_inline_markers_are_current_proof": False,
        "runtime_tests_run_in_reconciliation": True,
        "local_runtime_suite_run_in_reconciliation": False,
    }
    for key, value in expected.items():
        if overlay.get(key) != value:
            errors.append(f"manifest post_519_reconciliation.{key}: expected {value!r}, got {overlay.get(key)!r}")
    reconciliation = lifecycle.get("documentation_reconciliation", {})
    if reconciliation.get("review_status") != "IN_PROGRESS" or reconciliation.get("publication") != PUBLICATION:
        errors.append("lifecycle: editorial review and the GitHub publication reference must be recorded separately")
    if "documentation_draft_pr_state" in overlay or "draft_pr_state" in reconciliation:
        errors.append("documentation reconciliation must resolve publication status from GitHub")
    if "UNRESOLVED" not in overlay.get("independent_acceptance_discrepancy", ""):
        errors.append("manifest: independent acceptance discrepancy must remain explicitly UNRESOLVED")
    for key, value in {
        "localized_readmes": "all_nine_supported_locales_current_post_rrtic_no_refresh_needed",
        "localized_readme_source_checkpoint": "51c205fe048fd69d39fcd47b43e042a50de432bc",
        "full_parity_current_locales": list(LOCALES),
        "full_parity_refresh_needed_locales": [],
        "d1_source_checkpoint": "51c205fe048fd69d39fcd47b43e042a50de432bc",
        "d1_current_locales": list(LOCALES),
    }.items():
        if docs.get(key) != value:
            errors.append(f"manifest documentation.{key}: historical baseline expected {value!r}")
    for key, value in {
        "localized_readmes": "all_nine_supported_locales_in_progress_post_519_editorial_review",
        "full_parity_current_locales": [], "full_parity_in_progress_locales": list(LOCALES),
        "full_parity_refresh_needed_locales": [],
        "d1_source_checkpoint": MAIN, "d1_current_locales": [], "d1_in_progress_locales": list(LOCALES),
    }.items():
        if overlay.get(key) != value:
            errors.append(f"manifest post_519_reconciliation.{key}: expected current overlay value {value!r}")
    expected_d1_documents = {
        locale: [f"docs/{locale}/{name}" for name in ("README.md", "QUICKSTART.md", "STATUS.md", "IMPLEMENTATION_STATUS.md")]
        for locale in LOCALES
    }
    if overlay.get("d1_in_progress_documents") != expected_d1_documents:
        errors.append("manifest post_519_reconciliation.d1_in_progress_documents: current D1 locale scope differs")
    hist = docs.get("historical_localization_checkpoint", {})
    if hist.get("localized_readmes") != "all_nine_supported_locales_current_post_rrtic_no_refresh_needed":
        errors.append("manifest: original localized README checkpoint was not preserved as history")
    if hist.get("d1_source_checkpoint") != "51c205fe048fd69d39fcd47b43e042a50de432bc":
        errors.append("manifest: historical D1 source checkpoint is missing or changed")

    files = ["README.md", *[f"README.{loc}.md" for loc in LOCALES]]
    files.extend(f"docs/{loc}/{name}" for loc in LOCALES for name in LOCALE_FILES)
    for relative in files:
        path = root / relative
        if not path.is_file():
            errors.append(f"missing reconciliation surface: {relative}")
            continue
        text = path.read_text(encoding="utf-8")
        marker_count = text.count(MARKER)
        if marker_count != 1:
            errors.append(f"{relative}: expected exactly one current post-#519 marker, found {marker_count}")
        for raw in LINK.findall(text):
            target = raw.strip().strip("<>")
            if not target or target.startswith(("#", "http://", "https://", "mailto:")):
                continue
            target = unquote(target.split(maxsplit=1)[0].split("#", 1)[0].split("?", 1)[0])
            if not target:
                continue
            resolved = (path.parent / target).resolve()
            try:
                resolved.relative_to(root.resolve())
            except ValueError:
                errors.append(f"{relative}: link escapes repository: {raw!r}")
                continue
            if not resolved.exists():
                errors.append(f"{relative}: broken local link: {raw!r}")
    ledger = (root / "docs/TRANSLATION_STATUS.md").read_text(encoding="utf-8")
    for marker in (
        "## Post-#519 reconciliation — 2026-11-29", f"main@{MAIN}", "`IN_PROGRESS`",
        PR_URL, "No native-speaker certification was performed",
    ):
        if marker not in ledger:
            errors.append(f"translation ledger missing current overlay marker {marker!r}")
    return errors


def main() -> int:
    errors = collect_overlay_errors()
    if errors:
        print("Post-#519 documentation overlay validation failed:")
        for error in errors:
            print(f"  - {error}")
        return 1
    print(f"Post-#519 documentation overlay consistent: main@{MAIN}; locales=9 IN_PROGRESS; native-speaker certification=not performed; hosted CI executed; no local runtime suite run")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
