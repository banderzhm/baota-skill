"""Generate explicit BT Panel API wrappers from the official documentation.

Usage: python tools/generate_api_wrappers.py
The generated module deliberately uses named parameters and never ``**params``.
"""
from __future__ import annotations

import html
import re
import keyword
import subprocess
import sys
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = "https://docs.bt.cn/api/"
OUT = Path(__file__).resolve().parents[1] / "btpanel" / "generated_api.py"


def fetch(url: str) -> str:
    req = Request(url, headers={"User-Agent": "btpanel-sdk-generator/1.0"})
    return urlopen(req, timeout=30).read().decode("utf-8", "replace")


def text(value: str) -> str:
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", value))).strip()


def safe_name(name: str) -> str:
    candidate = re.sub(r"\W", "_", name)
    if not candidate or candidate[0].isdigit() or keyword.iskeyword(candidate):
        candidate += "_"
    return candidate


def main() -> None:
    index = fetch(ROOT)
    modules = re.findall(r'href="/api/([a-z0-9_]+)/"', index)
    modules = list(dict.fromkeys(modules))
    lines = ["# Generated from https://docs.bt.cn/api/; do not edit manually.", "from typing import Any", "", ""]
    for module in modules:
        page = fetch(ROOT + module + "/")
        actions = re.findall(r'href="/api/' + re.escape(module) + r'/([a-zA-Z0-9_]+)"', page)
        actions = [a for a in dict.fromkeys(actions) if a != "index"]
        cls = "".join(part.title() for part in module.split("_"))
        module_path = "mod/java/project" if module == "java" else module
        lines += [f"class {cls}API:", "    def __init__(self, client):", f'        self.client = client.module("{module_path}")', ""]
        for action in actions:
            try:
                detail = fetch(ROOT + module + "/" + action)
            except Exception:
                detail = ""
            title_match = re.search(r"<h1[^>]*>(.*?)</h1>", detail, re.S)
            meaning = text(title_match.group(1)) if title_match else action
            summary_match = re.search(r"<h1[^>]*>.*?</h1>(.*?)(?:<h2|<h3|$)", detail, re.S)
            summary = text(summary_match.group(1))[:180] if summary_match else ""
            output_match = re.search(r"输出参数(.*?)(?:<h2|<h3|$)", detail, re.S)
            output_names = []
            if output_match:
                for row in re.findall(r"<tr[^>]*>(.*?)</tr>", output_match.group(1), re.S):
                    cells = [text(c) for c in re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", row, re.S)]
                    if cells and re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", cells[0]) and cells[0] not in {"参数名称", "字段"}:
                        output_names.append(cells[0])
            names = []
            for row in re.findall(r"<tr[^>]*>(.*?)</tr>", detail, re.S):
                cells = [text(c) for c in re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", row, re.S)]
                if cells and re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", cells[0]) and cells[0] not in {"参数名称", "request_time", "request_token"}:
                    names.append(cells[0])
            names = list(dict.fromkeys(names))
            signature = ", ".join(f"{safe_name(n)}: Any = None" for n in names)
            payload = ", ".join(f"{n!r}: {safe_name(n)}" for n in names)
            payload = "{" + payload + "}" if payload else "{}"
            returned = "、".join(dict.fromkeys(output_names)) or "官方响应对象"
            doc = f"""        \"\"\"{meaning}。{summary}\n\n返回：{returned}。\n官方参考：{ROOT}{module}/{action}\"\"\""""
            if module == "java" and action == "create_spring_boot_project":
                lines += [f"    def {action}(self, *, {signature}) -> Any:", doc, f'        import json', f'        return self.client.client.request("{module_path}", "{action}", {{"data": json.dumps({payload}, ensure_ascii=False, separators=(",", ":"))}})', ""]
            else:
                lines += [f"    def {action}(self, *, {signature}) -> Any:" if signature else f"    def {action}(self) -> Any:", doc, f'        return self.client.client.request("{module_path}", "{action}", {payload})', ""]
        lines.append("")
    OUT.write_text("\n".join(lines), encoding="utf-8")
    # Keep generated signatures, docstrings, and call expressions aligned.
    subprocess.run([sys.executable, "-m", "black", str(OUT)], check=True)
    print(f"generated {len(modules)} modules -> {OUT}")


if __name__ == "__main__":
    main()
