"""将自定义域名和进程规则写入两份 subconverter 模板。"""

import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
TEMPLATES = ("Full.ini", "Full_Proxy.ini")
BEGIN = "; BEGIN custom-rules.yaml\n"
END = "; END custom-rules.yaml\n"
LABEL = r"[a-z0-9_](?:[a-z0-9_-]{0,61}[a-z0-9_])?"


def render_rules(data, groups):
    if not isinstance(data, dict) or set(data) != {"rules"} or not isinstance(data["rules"], list):
        raise ValueError("custom-rules.yaml 需要一个 rules 列表，清空时请写 rules: []")

    seen = set()
    lines = []
    for i, rule in enumerate(data["rules"], 1):
        if not isinstance(rule, str) or rule.count(",") != 2 or len(rule.splitlines()) != 1:
            raise ValueError(f"第 {i} 条规则应为 类型,匹配内容,策略组")
        kind, value, group = (field.strip() for field in rule.split(","))
        if group not in groups:
            raise ValueError(f"第 {i} 条规则的分组在模板中不存在或名称不一致 {group!r}")
        if kind in ("DOMAIN", "DOMAIN-SUFFIX"):
            valid = len(value) <= 253 and all(
                re.fullmatch(LABEL, label, re.ASCII | re.I) for label in value.split(".")
            )
        elif kind == "DOMAIN-KEYWORD":
            valid = re.fullmatch(r"[a-zA-Z0-9_.-]+", value)
        elif kind == "PROCESS-NAME":
            valid = re.fullmatch(r"[\w.-]+(?: +[\w.-]+)*", value)
        else:
            raise ValueError(f"第 {i} 条规则的类型不支持 {kind!r}")
        if not valid:
            raise ValueError(f"第 {i} 条规则的 {kind} 匹配内容无效 {value!r}")
        key = (kind, value.lower())
        if key in seen:
            raise ValueError(f"第 {i} 条规则有重复或冲突 {key}")
        seen.add(key)
        lines.append(f"ruleset={group},[]{kind},{value}\n")
    return "".join(lines)


def sync(root):
    templates = {root / name: (root / name).read_text(encoding="utf-8") for name in TEMPLATES}
    groups = set.intersection(*(
        set(re.findall(r"^custom_proxy_group=([^`\n]+)`", text, re.MULTILINE))
        for text in templates.values()
    ))
    data = yaml.safe_load((root / "custom-rules.yaml").read_text(encoding="utf-8"))
    block = render_rules(data, groups | {"DIRECT", "REJECT"})

    updates = {}
    for path, text in templates.items():
        if text.count(BEGIN) != 1 or text.count(END) != 1 or text.index(END) < text.index(BEGIN):
            raise ValueError(f"{path.name} 的自定义规则标记缺失、重复或顺序错误")
        new_text = text.split(BEGIN)[0] + BEGIN + block + END + text.split(END)[1]
        if new_text != text:
            updates[path] = new_text
    for path, text in updates.items():
        path.write_text(text, encoding="utf-8", newline="\n")
        print(f"已更新 {path.name}")


if __name__ == "__main__":
    sync(ROOT)
