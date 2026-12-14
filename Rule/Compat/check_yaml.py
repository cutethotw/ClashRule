#!/usr/bin/env python3
"""离线检查从订阅转换器下载的完整 Clash YAML。需 Python 3.8+ 和 PyYAML。
python3 check_yaml.py result.yaml
python3 check_yaml.py result.yaml --root .
--root 是解压后含 GeneralClashRule-Compat.ini 和 Rule/Compat/ 的目录。
不联网，不输出节点名称、地址、密码或规则原文。仅验证本方案的结构和分流规则。
"""
import argparse
import ipaddress
import sys
from pathlib import Path
from urllib.parse import urlsplit

try:
    import yaml
except ImportError:
    sys.exit("缺少 PyYAML，请先运行 python3 -m pip install PyYAML")


class CheckError(Exception):
    pass


def require(ok, message):
    if not ok:
        raise CheckError(message)


def parse_rule(line, pos):
    """统一空格和 IPv6 CIDR 的等价写法，同时保留规则顺序和 no-resolve。"""
    require(isinstance(line, str), pos + " 应为字符串")
    items = [s.strip() for s in line.split(",")]
    kind = items[0]
    require(kind not in ("IP-ASN", "SRC-IP-ASN"), pos + " 含 ASN 规则")
    require(kind in ("DOMAIN", "DOMAIN-SUFFIX", "IP-CIDR", "IP-CIDR6", "GEOIP", "MATCH"),
            pos + " 使用了兼容版以外的规则类型")
    allow_flag = kind in ("IP-CIDR", "IP-CIDR6", "GEOIP")
    count = 2 if kind == "MATCH" else 3
    require(all(items) and (len(items) == count or
            (allow_flag and len(items) == 4 and items[3] == "no-resolve")),
            pos + " 字段数量、内容或 no-resolve 有误")
    if kind in ("IP-CIDR", "IP-CIDR6"):
        try:
            net = ipaddress.ip_network(items[1])
        except ValueError:
            raise CheckError(pos + " 的 CIDR 无效或未按网段对齐") from None
        require("/" in items[1] and (kind != "IP-CIDR6" or net.version == 6),
                pos + " 的地址版本或前缀长度有误")
        items[:2] = ["IP-CIDR6" if net.version == 6 else "IP-CIDR", str(net)]
    return tuple(items)


def expected_rules(root):
    """在本地按 INI 顺序读取列表，不请求远程 URL。"""
    ini = root / "GeneralClashRule-Compat.ini"
    for i, line in enumerate(ini.read_text(encoding="utf-8-sig").splitlines(), 1):
        key, _, value = line.strip().partition("=")
        if key.strip() != "ruleset":
            continue
        pos = f"INI 第 {i} 行"
        target, _, source = value.partition(",")
        source = source.strip()
        if source.startswith("[]"):
            entries = [source[2:]]
        else:
            path = urlsplit(source.split(",")[0]).path
            name = path.split("/")[-1]
            require(("/" + path).endswith("/Rule/Compat/" + name) and name.endswith(".list"),
                    pos + " 未引用 Rule/Compat/ 下的列表")
            entries = (root / "Rule" / "Compat" / name).read_text(encoding="utf-8-sig").splitlines()
        used = 0
        for j, raw in enumerate(entries, 1):
            raw = raw.strip()
            if not raw or raw.startswith(("#", ";", "//")):
                continue
            parts = raw.split(",")
            if raw == "FINAL":
                parts = ["MATCH"]
            parts.insert(2, target.strip())
            yield parse_rule(",".join(parts), pos + f" 的第 {j} 条源数据")
            used += 1
        require(used, pos + " 引用的列表为空")


def check(doc, root):
    require(isinstance(doc, dict), "请使用完整的 YAML 配置")
    for key in ("proxies", "proxy-groups", "rules"):
        require(isinstance(doc.get(key), list) and doc[key], key + " 缺失、为空或格式错误")
    names = {"DIRECT", "REJECT"}
    groups = {}
    for key in ("proxies", "proxy-groups"):
        for index, obj in enumerate(doc[key], 1):
            pos = f"{key} 第 {index} 项"
            name = obj.get("name") if isinstance(obj, dict) else None
            require(isinstance(name, str) and name.strip() and name not in names,
                    pos + " 名称为空、重复或与内置策略冲突")
            names.add(name)
            if key == "proxy-groups":
                members = obj.get("proxies")
                require(isinstance(members, list) and members, pos + " 策略组为空或未展开")
                groups[name] = members

    # 拓扑检查只关注组与组之间的依赖。报错使用序号以免显示节点信息。
    deps = {}
    for index, (name, members) in enumerate(groups.items(), 1):
        require(all(isinstance(m, str) and m in names for m in members),
                f"第 {index} 个策略组引用了不存在的节点或组")
        deps[name] = set(members).intersection(groups)
    while deps:
        ready = {key for key, children in deps.items() if not children}
        require(ready, "策略组存在循环引用")
        deps = {key: children - ready for key, children in deps.items() if key not in ready}

    if root:
        expected_groups = {}
        for line in (root / "GeneralClashRule-Compat.ini").read_text(encoding="utf-8-sig").splitlines():
            if line.strip().startswith("custom_proxy_group="):
                name, typ, *_ = line.strip().split("=", 1)[1].split(chr(96))
                require(name not in expected_groups, "INI 中存在重名策略组")
                expected_groups[name] = typ
        actual_groups = {x["name"]: x.get("type") for x in doc["proxy-groups"]}
        for name, typ in expected_groups.items():
            require(actual_groups.get(name) == typ, "策略组缺失或类型与 INI 不一致")
            require(groups[name] != ["DIRECT"], "有策略组仅含 DIRECT，请检查节点筛选和转换结果")
    rules = doc["rules"]
    expected = list(expected_rules(root)) if root else None
    for i, line in enumerate(rules, 1):
        pos = f"rules 第 {i} 条"
        rule = parse_rule(line, pos)
        require((rule[0] == "MATCH") == (i == len(rules)), "仅最后一条规则应为 MATCH")
        require(rule[1 if rule[0] == "MATCH" else 2] in names, pos + " 引用了不存在的策略")
        if expected is not None:
            require(i <= len(expected) and rule == expected[i-1], pos + " 与本地展开结果不一致")
    if expected is not None:
        require(len(rules) == len(expected), "规则总数与本地展开结果不一致")
    print(f"检查通过，共 {len(groups)} 个策略组、{len(rules)} 条规则。" +
          ("与本地 INI 展开结果逐条一致。" if root else "未比对本地 INI。"))


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("file", type=Path, help="转换后的本地 YAML 文件")
    parser.add_argument("--root", type=Path, help="可选，兼容版 INI 所在目录")
    args = parser.parse_args()
    try:
        check(yaml.safe_load(args.file.read_text(encoding="utf-8-sig")), args.root)
    except CheckError as exc:
        sys.exit("检查未通过，" + str(exc))
    except yaml.YAMLError as exc:
        mark = getattr(exc, "problem_mark", None)
        sys.exit("YAML 解析失败" + (f"，请检查第 {mark.line + 1} 行" if mark else ""))
    except (OSError, UnicodeError):
        sys.exit("文件读取失败，请检查本地路径、权限和 UTF-8 编码")
    except Exception:
        sys.exit("检查未完成，请核对文件结构。为保护订阅信息已隐藏异常详情。")


if __name__ == "__main__":
    main()
