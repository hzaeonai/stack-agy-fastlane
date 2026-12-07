#!/usr/bin/env python3
"""校验 stack-agy-fastlane 规则文件的体积与估算 Token 预算。"""

from __future__ import annotations

import json
import math
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGIN_DIR = ROOT / "plugin"
MANIFEST = PLUGIN_DIR / "plugin.json"
RULES = PLUGIN_DIR / "rules" / "AGENTS.md"

MAX_LINES = 40
MAX_EST_TOKENS = 600


def estimate_tokens(text: str) -> int:
    cjk_chars = len(re.findall(r"[\u4e00-\u9fff]", text))
    other_text = re.sub(r"[\u4e00-\u9fff]", " ", text)
    other_words = len(re.findall(r"[A-Za-z0-9_./-]+|[^\sA-Za-z0-9_./-]", other_text))
    # 中文字符约 0.7~1.0 token，英文/符号词约 1.2 token，取偏保守上界
    return math.ceil(cjk_chars * 0.9 + other_words * 1.15)


def main() -> int:
    errors: list[str] = []

    if not MANIFEST.is_file():
        errors.append(f"缺少 plugin.json: {MANIFEST}")
    else:
        data = json.loads(MANIFEST.read_text(encoding="utf-8"))
        if data.get("name") != "stack-agy-fastlane":
            errors.append(f"plugin.json name 应为 stack-agy-fastlane，实际为 {data.get('name')!r}")
        prompts = data.get("suggestedPrompts", [])
        if len(prompts) > 3:
            errors.append(f"suggestedPrompts 超过 3 条（当前 {len(prompts)} 条）")

    if not RULES.is_file():
        errors.append(f"缺少规则文件: {RULES}")
        print("\n".join(errors), file=sys.stderr)
        return 1

    content = RULES.read_text(encoding="utf-8")
    lines = [ln for ln in content.splitlines() if ln.strip()]
    chars = len(content)
    est_tokens = estimate_tokens(content)

    print(f"规则文件: {RULES}")
    print(f"非空行数: {len(lines)} / 上限 {MAX_LINES}")
    print(f"总字符数: {chars}")
    print(f"估算 Token: ~{est_tokens} / 上限 {MAX_EST_TOKENS}")

    if len(lines) > MAX_LINES:
        errors.append(f"规则非空行数超预算: {len(lines)} > {MAX_LINES}")
    if est_tokens > MAX_EST_TOKENS:
        errors.append(f"规则估算 Token 超预算: {est_tokens} > {MAX_EST_TOKENS}")

    if errors:
        print("校验失败:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print("校验通过：规则精简、预算健康。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
