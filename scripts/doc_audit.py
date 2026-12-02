"""
Zero-dependency CLI auditor for beginner-friendly technical documentation and HTML demos.
Subcommands:
  - audit-md  : Check inline abbreviation expansions and flag potentially unexplained jargon.
  - audit-html: Check adaptive light/dark theme support, DOM/handler consistency, and JS syntax.
"""

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


HIGH_RISK_JARGON = [
    "单一模式阈值",
    "集合基数",
    "裂项相消",
    "指数移动平均",
    "双阈值迟滞",
    "不灵敏缓冲带",
    "预测模式",
    "在线更新",
    "二元判决",
    "离散查表索引",
    "量化残余偏差",
    "滞后错位",
    "桥接合并",
]

EXPLANATION_CUES = (
    "（",
    "(",
    "即",
    "就是",
    "是指",
    "指",
    "类似",
    "比如",
    "例如",
    "大白话",
    "用来",
    "意思",
    "：",
    ":",
)


def extract_glossary_terms(lines: list[str]) -> list[str]:
    """Extract abbreviations/terms from a Markdown glossary table (## 术语对照)."""
    terms: list[str] = []
    in_glossary = False
    for line in lines:
        s = line.strip()
        if re.match(r"^##\s+.*术语", s):
            in_glossary = True
            continue
        if in_glossary and s.startswith("---"):
            break
        if in_glossary and s.startswith("|") and not s.startswith("|---"):
            cells = [c.strip() for c in s.strip("|").split("|")]
            if not cells or "缩写" in cells[0]:
                continue
            raw = re.sub(r"\*+", "", cells[0]).strip()
            for part in re.split(r"\s*/\s*", raw):
                part = part.strip()
                if part and len(part) >= 2:
                    terms.append(part)
    # Sort longest-first to avoid substring collisions (e.g., 5G NR before 5G)
    return sorted(set(terms), key=len, reverse=True)


def audit_markdown(
    md_path: Path, extra_terms: list[str], strict_jargon: bool, check_depth: bool = False
) -> tuple[dict, int]:
    """Audit a Markdown file for inline abbreviation expansion, unexplained jargon, and explanation depth."""
    if not md_path.exists():
        raise FileNotFoundError(f"Markdown file not found: {md_path}")

    raw_text = md_path.read_text(encoding="utf-8")
    lines = raw_text.splitlines()
    terms = sorted(set(extract_glossary_terms(lines) + extra_terms), key=len, reverse=True)

    in_code = False
    in_math = False
    in_glossary = False
    abbr_issues: list[dict] = []
    jargon_warnings: list[dict] = []

    for idx, line in enumerate(lines, 1):
        s = line.strip()
        if s.startswith("```"):
            in_code = not in_code
            continue
        if s == "$$":
            in_math = not in_math
            continue
        if in_code or in_math:
            continue
        if re.match(r"^##\s+.*术语", s):
            in_glossary = True
            continue
        if in_glossary and s.startswith("---"):
            in_glossary = False
            continue
        if in_glossary:
            continue
        if (
            not s
            or s.startswith("#")
            or s.startswith("---")
            or s.startswith("<img")
            or s.startswith("|---")
            or s.startswith("| 缩写")
            or s.startswith("| 符号")
            or s.startswith("| 概念")
        ):
            continue

        cleaned = re.sub(r"\$[^$]+\$", "", line)
        cleaned = re.sub(r"`[^`]+`", "", cleaned)

        matched_spans: list[tuple[int, int]] = []
        for t in terms:
            pat = r"(?<![A-Za-z0-9-])" + re.escape(t) + r"(?![A-Za-z0-9-])"
            m = re.search(pat, cleaned)
            if not m:
                continue
            # Skip if this match is inside a longer term already matched on this line
            if any(a <= m.start() and m.end() <= b for a, b in matched_spans):
                continue
            matched_spans.append((m.start(), m.end()))
            after = cleaned[m.end() :]
            if not re.match(r"^(\*\*)?\s*[（(][A-Za-z0-9][^）)]*[，,][^）)]+[）)]", after):
                # Ignore generic English paper titles / proper phrases like "Real-Time AI System"
                if t == "AI" and re.search(r"Real-Time AI|NextG", cleaned):
                    continue
                abbr_issues.append(
                    {
                        "line": idx,
                        "term": t,
                        "snippet": line.strip()[:140],
                    }
                )

        if re.match(r"^\*\*.*\*\*$", s):
            continue

        for jargon in HIGH_RISK_JARGON:
            pos = cleaned.find(jargon)
            if pos == -1:
                continue
            before_win = cleaned[max(0, pos - 35) : pos]
            after_win = cleaned[pos + len(jargon) : pos + len(jargon) + 45]
            if not (
                any(cue in after_win for cue in EXPLANATION_CUES)
                or any(cue in before_win for cue in ("即", "（", "(", "称为", "叫做"))
            ):
                jargon_warnings.append(
                    {
                        "line": idx,
                        "jargon": jargon,
                        "snippet": line.strip()[:140],
                    }
                )

    depth_checks = {
        "has_principle_or_formula_breakdown": bool(
            re.search(r"零基础拆解|科学原理|方法全景定位|物理含义|公式分层拆解", raw_text)
        ),
        "has_program_execution_flow": bool(
            re.search(r"程序执行|调用链|主循环|执行流|端到端.*流|函数契约|单步.*走查", raw_text)
        ),
        "has_data_contract_or_trace": bool(
            re.search(r"数据结构|张量维度|输入参数|单步.*走查|运行走查|状态变量", raw_text)
        ),
        "has_boundary_and_attribution": bool(
            re.search(r"反推机理|因果解释|适用边界|代价|负结果|诚实边界|证据边界", raw_text)
        ),
    }

    passed = (
        len(abbr_issues) == 0
        and (not strict_jargon or len(jargon_warnings) == 0)
        and (not check_depth or all(depth_checks.values()))
    )
    report = {
        "file": str(md_path),
        "terms_checked": terms,
        "abbreviation_issues_count": len(abbr_issues),
        "abbreviation_issues": abbr_issues,
        "jargon_warnings_count": len(jargon_warnings),
        "jargon_warnings": jargon_warnings,
        "depth_check_enabled": check_depth,
        "depth_checks": depth_checks,
        "passed": passed,
    }
    return report, (0 if passed else 1)


def audit_html(html_path: Path) -> tuple[dict, int]:
    """Audit an interactive HTML demo for adaptive theming, DOM/handler integrity, and JS syntax."""
    if not html_path.exists():
        raise FileNotFoundError(f"HTML file not found: {html_path}")

    html = html_path.read_text(encoding="utf-8")
    scripts = re.findall(r"<script(?:\s+[^>]*)?>(.*?)</script>", html, flags=re.S)
    inline_js = "\n".join(s for s in scripts if s.strip())

    node_status = "skipped (node not found)"
    node_error = ""
    node_bin = shutil.which("node")
    if node_bin and inline_js.strip():
        fd, tmp_js = tempfile.mkstemp(suffix=".js")
        os.close(fd)
        try:
            Path(tmp_js).write_text(inline_js, encoding="utf-8")
            proc = subprocess.run([node_bin, "--check", tmp_js], capture_output=True, text=True)
            if proc.returncode == 0:
                node_status = "passed"
            else:
                node_status = "failed"
                node_error = proc.stderr.strip()
        finally:
            if os.path.exists(tmp_js):
                os.remove(tmp_js)

    ids_in_html = set(re.findall(r'id="([^"]+)"', html))
    ids_in_js = set(re.findall(r"getElementById\(['\"]([^'\"]+)['\"]\)", inline_js))
    missing_ids = sorted(ids_in_js - ids_in_html)

    handlers_in_html = set(re.findall(r'on(?:click|input|change)="([A-Za-z0-9_]+)\(', html))
    funcs_in_js = set(re.findall(r"function\s+([A-Za-z0-9_]+)\s*\(", inline_js))
    missing_handlers = sorted(handlers_in_html - funcs_in_js)

    theme_checks = {
        "has_color_scheme_meta": 'name="color-scheme"' in html,
        "has_prefers_dark_media": "@media (prefers-color-scheme: dark)" in html,
        "has_data_theme_dark": 'data-theme="dark"' in html,
        "has_match_media_listener": "matchMedia" in inline_js,
    }

    optical_acrylic_checks = {
        "has_backdrop_filter": "backdrop-filter" in html,
        "has_recessed_depth": "--recess-inner-shadow" in html,
        "has_reduced_motion": "prefers-reduced-motion" in html,
    }

    quality_checks = {
        "no_tailwind_cdn": "cdn.tailwindcss.com" not in html,
        "has_tabular_nums": "tabular-nums" in html,
        "svg_has_viewbox": ("<svg" not in html) or ("viewBox=" in html),
        "no_hardcoded_dark_hex_in_js": not bool(
            re.search(r"#(?:0b1120|131c31|1e293b|e2e8f0|94a3b8)\b", inline_js, re.I)
        ),
    }

    passed = (
        node_status != "failed"
        and len(missing_ids) == 0
        and len(missing_handlers) == 0
        and all(theme_checks.values())
        and all(optical_acrylic_checks.values())
        and all(quality_checks.values())
    )
    report = {
        "file": str(html_path),
        "node_check": node_status,
        "node_error": node_error,
        "missing_ids": missing_ids,
        "missing_handlers": missing_handlers,
        "theme_checks": theme_checks,
        "optical_acrylic_checks": optical_acrylic_checks,
        "quality_checks": quality_checks,
        "passed": passed,
    }
    return report, (0 if passed else 1)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Audit beginner-friendly Markdown docs and adaptive HTML demos."
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_md = sub.add_parser("audit-md", help="Audit a Markdown document")
    p_md.add_argument("file", help="Path to Markdown file")
    p_md.add_argument("--terms", help="Optional JSON file with extra abbreviation list")
    p_md.add_argument("--strict-jargon", action="store_true", help="Fail if jargon warnings exist")
    p_md.add_argument(
        "--check-depth",
        action="store_true",
        help="Verify scientific principle closed-loop, program execution flow, data contract/trace, and boundary attribution",
    )
    p_md.add_argument("--output", required=True, help="Output JSON report path")

    p_html = sub.add_parser("audit-html", help="Audit an interactive HTML demo")
    p_html.add_argument("file", help="Path to HTML file")
    p_html.add_argument("--output", required=True, help="Output JSON report path")

    args = parser.parse_args()
    try:
        if args.command == "audit-md":
            extra: list[str] = []
            if args.terms:
                data = json.loads(Path(args.terms).read_text(encoding="utf-8"))
                if not isinstance(data, list):
                    raise ValueError("--terms JSON must be a list of strings")
                extra = [str(x) for x in data]
            report, code = audit_markdown(
                Path(args.file), extra, args.strict_jargon, check_depth=args.check_depth
            )
        else:
            report, code = audit_html(Path(args.file))

        out_path = Path(args.output)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
        print(
            f"Audit finished (passed={report['passed']}). Report written to: {out_path}"
        )
        return code
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
