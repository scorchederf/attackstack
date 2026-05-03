#!/usr/bin/env python3
"""Build a static MITRE ATT&CK Enterprise Obsidian vault."""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import shutil
import sys
import urllib.request
from collections import defaultdict
from pathlib import Path
from typing import Any
from urllib.parse import urlsplit, urlunsplit


MITRE_ENTERPRISE_URL = (
    "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/"
    "enterprise-attack/enterprise-attack.json"
)

ROOT = Path(__file__).resolve().parent
GENERATED_REL = Path("kb") / "mitre"
CURRENT_VAULT = ROOT / "vault"
WS_FOLDERS = [
    "mitre/tactics",
    "mitre/techniques",
    "mitre/tools",
    "mitre/data-sources",
    "mitre/data-components",
    "mitre/indexes",
]


def now() -> str:
    return dt.datetime.now().strftime("%Y-%m-%d %H:%M:%S")


class Logger:
    def __init__(self, path: Path, verbose: bool) -> None:
        self.path = path
        self.verbose = verbose
        self.path.parent.mkdir(parents=True, exist_ok=True)

    def info(self, message: str) -> None:
        line = f"[{now()}] [INFO] {message}"
        with self.path.open("a", encoding="utf-8") as handle:
            handle.write(line + "\n")
        if self.verbose:
            print(line)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Build the MITRE ATT&CK Obsidian vault.")
    parser.add_argument("--verbose", action="store_true")
    parser.add_argument("--force-download", action="store_true")
    parser.add_argument("--no-download", action="store_true")
    parser.add_argument("--vault-path", default="vault")
    parser.add_argument("--cache-path", default=".cache")
    parser.add_argument("--log-path", default="logs/build.log")
    return parser.parse_args()


def safe_resolve(path: Path, root: Path) -> Path:
    resolved_root = root.resolve()
    resolved_path = path.resolve()
    if resolved_path != resolved_root and resolved_root not in resolved_path.parents:
        raise ValueError(f"path escapes allowed root: {path}")
    return resolved_path


def project_path(value: str) -> Path:
    path = Path(value)
    if not path.is_absolute():
        path = ROOT / path
    return safe_resolve(path, ROOT)


def ensure_project_dirs(vault: Path, cache: Path, log_path: Path) -> None:
    cache.mkdir(parents=True, exist_ok=True)
    (cache / "schema").mkdir(parents=True, exist_ok=True)
    log_path.parent.mkdir(parents=True, exist_ok=True)
    vault.mkdir(parents=True, exist_ok=True)
    (vault / "ws").mkdir(parents=True, exist_ok=True)
    for folder in WS_FOLDERS:
        (vault / "ws" / folder).mkdir(parents=True, exist_ok=True)


def load_or_download_stix(cache: Path, force_download: bool, no_download: bool, logger: Logger) -> dict[str, Any]:
    enterprise_json = cache / "enterprise-attack.json"
    metadata_json = cache / "metadata.json"
    if enterprise_json.exists() and not force_download:
        logger.info("Loaded cached enterprise-attack.json")
        return json.loads(enterprise_json.read_text(encoding="utf-8"))
    if no_download:
        raise FileNotFoundError(f"{enterprise_json} does not exist and --no-download was set")

    logger.info("Downloading enterprise-attack.json")
    request = urllib.request.Request(MITRE_ENTERPRISE_URL, headers={"User-Agent": "attackstack-builder/1.0"})
    with urllib.request.urlopen(request, timeout=60) as response:
        raw = response.read()
    enterprise_json.write_bytes(raw)
    metadata_json.write_text(
        json.dumps(
            {
                "source_url": MITRE_ENTERPRISE_URL,
                "downloaded_at": dt.datetime.now(dt.timezone.utc).isoformat(),
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    logger.info("Downloaded enterprise-attack.json")
    return json.loads(raw.decode("utf-8"))


def is_live(obj: dict[str, Any]) -> bool:
    return not obj.get("revoked") and not obj.get("x_mitre_deprecated")


def first_external_id(obj: dict[str, Any]) -> str:
    for ref in obj.get("external_references", []):
        external_id = ref.get("external_id")
        if external_id:
            return str(external_id)
    return ""


def first_url(obj: dict[str, Any]) -> str:
    for ref in obj.get("external_references", []):
        url = ref.get("url")
        if url:
            return str(url)
    return ""


def slugify(value: str) -> str:
    cleaned = re.sub(r"[^A-Za-z0-9._-]+", "-", value.strip().lower())
    cleaned = re.sub(r"-+", "-", cleaned).strip("-._")
    return cleaned or "untitled"


def tag_slug(value: str) -> str:
    return slugify(value.replace("macOS", "mac"))


def tool_slug(value: str) -> str:
    cleaned = re.sub(r"[^A-Za-z0-9]+", "_", value.strip().lower())
    cleaned = re.sub(r"_+", "_", cleaned).strip("_")
    return cleaned or "untitled"


def filename_for(obj: dict[str, Any]) -> str:
    mitre_id = first_external_id(obj) or obj.get("id", "unknown")
    if obj.get("type") == "tool":
        return f"{tool_slug(str(obj.get('name', 'untitled')))}_{mitre_id.lower()}.md"
    return f"{mitre_id}-{slugify(str(obj.get('name', 'untitled')))}.md"


def markdown_code_span(value: str) -> str:
    backticks = max((len(match.group(0)) for match in re.finditer(r"`+", value)), default=0)
    delimiter = "`" * (backticks + 1)
    if value.startswith("`") or value.endswith("`"):
        return f"{delimiter} {value} {delimiter}"
    return f"{delimiter}{value}{delimiter}"


CITATION_PATTERN = re.compile(r"\(Citation:\s*([^)]+?)\)")
MARKDOWN_LINK_PATTERN = re.compile(r"\[([^\]]+)\]\((https://attack\.mitre\.org/[^)]+)\)")


def reference_label(ref: dict[str, Any]) -> str:
    source = str(ref.get("source_name", "reference")).strip() or "reference"
    external_id = str(ref.get("external_id", "")).strip()
    return f"{source} {external_id}".strip() if external_id else source


def reference_lookup(obj: dict[str, Any]) -> dict[str, dict[str, Any]]:
    lookup = {}
    for ref in obj.get("external_references", []):
        source = str(ref.get("source_name", "")).strip()
        if source:
            lookup[source] = ref
    return lookup


def normalize_attack_url(url: str) -> str:
    parts = urlsplit(url.strip())
    path = parts.path.rstrip("/")
    return urlunsplit((parts.scheme.lower(), parts.netloc.lower(), path, "", ""))


def generated_folder_for(obj: dict[str, Any]) -> str | None:
    return {
        "x-mitre-tactic": "tactics",
        "attack-pattern": "techniques",
        "tool": "tools",
        "x-mitre-data-source": "data-sources",
        "x-mitre-data-component": "data-components",
    }.get(str(obj.get("type", "")))


def attack_url_link(current_file: Path, kb: Path, data: AttackData, url: str, label: str) -> str:
    target = data.by_mitre_url.get(normalize_attack_url(url))
    if not target:
        return f"[{label}]({url})"
    folder = generated_folder_for(target)
    if not folder:
        return f"[{label}]({url})"
    return markdown_link(current_file, kb / folder / filename_for(target), label)


def reference_link(current_file: Path, kb: Path, data: AttackData, ref: dict[str, Any]) -> str:
    label = reference_label(ref)
    url = str(ref.get("url", "")).strip()
    if not url:
        return label
    return attack_url_link(current_file, kb, data, url, label)


def render_description(
    value: str,
    obj: dict[str, Any],
    current_file: Path,
    kb: Path,
    data: AttackData,
) -> tuple[str, set[str]]:
    cited_sources: set[str] = set()

    def replace_code(match: re.Match[str]) -> str:
        return markdown_code_span(match.group(1))

    rendered = re.sub(r"<code>(.*?)</code>", replace_code, value, flags=re.DOTALL)
    refs_by_source = reference_lookup(obj)

    def replace_markdown_link(match: re.Match[str]) -> str:
        return attack_url_link(current_file, kb, data, match.group(2), match.group(1))

    def replace_citation(match: re.Match[str]) -> str:
        source_name = match.group(1).strip()
        ref = refs_by_source.get(source_name)
        if not ref:
            return match.group(0)
        cited_sources.add(source_name)
        url = str(ref.get("url", "")).strip()
        if not url:
            return match.group(0)
        return f"({attack_url_link(current_file, kb, data, url, source_name)})"

    rendered = MARKDOWN_LINK_PATTERN.sub(replace_markdown_link, rendered)
    return CITATION_PATTERN.sub(replace_citation, rendered), cited_sources


def yaml_scalar(value: Any) -> str:
    if isinstance(value, bool):
        return "true" if value else "false"
    if value is None:
        return "null"
    if isinstance(value, (int, float)):
        return str(value)
    if isinstance(value, (dict, list)):
        return json.dumps(value, ensure_ascii=False)
    return json.dumps(str(value))


def yaml_block(mapping: dict[str, Any]) -> str:
    lines = ["---"]
    for key, value in mapping.items():
        if isinstance(value, list):
            if value:
                if all(isinstance(item, dict) for item in value):
                    lines.append(f"{key}:")
                    for item in value:
                        first = True
                        for item_key, item_value in item.items():
                            prefix = "  - " if first else "    "
                            lines.append(f"{prefix}{item_key}: {yaml_scalar(item_value)}")
                            first = False
                elif any(isinstance(item, (dict, list)) for item in value):
                    lines.append(f"{key}: {yaml_scalar(value)}")
                else:
                    lines.append(f"{key}:")
                    lines.extend(f"  - {yaml_scalar(item)}" for item in value)
            else:
                lines.append(f"{key}: []")
        else:
            lines.append(f"{key}: {yaml_scalar(value)}")
    lines.append("---")
    return "\n".join(lines)


PLATFORM_TAGS = {
    "Windows": "os/windows",
    "macOS": "os/mac",
    "Linux": "os/linux",
    "Containers": "os/containers",
    "IaaS": "os/iaas",
    "SaaS": "os/saas",
    "Network Devices": "os/network-devices",
    "Office Suite": "os/office-suite",
    "ESXi": "os/esxi",
    "Identity Provider": "os/identity-provider",
}


def status_tags(obj: dict[str, Any]) -> list[str]:
    tags = []
    if obj.get("revoked"):
        tags.append("status/revoked")
    if obj.get("x_mitre_deprecated"):
        tags.append("status/deprecated")
    return tags


def platform_tags(platforms: list[str]) -> list[str]:
    return [PLATFORM_TAGS.get(platform, f"os/{tag_slug(platform)}") for platform in platforms]


def frontmatter_external_references(obj: dict[str, Any]) -> list[dict[str, str]]:
    references = []
    for ref in obj.get("external_references", []):
        entry = {
            key: str(ref.get(key, "")).strip()
            for key in ["source_name", "external_id", "url"]
            if str(ref.get(key, "")).strip()
        }
        if entry:
            references.append(entry)
    return references


def common_frontmatter(obj: dict[str, Any], page_type: str, tags: list[str], extra: dict[str, Any] | None = None) -> str:
    mapping: dict[str, Any] = {
        "title": obj.get("name", ""),
        "mitre_id": first_external_id(obj),
        "type": page_type,
        "stix_id": obj.get("id", ""),
        "created": obj.get("created", ""),
        "modified": obj.get("modified", ""),
        "version": obj.get("x_mitre_version", ""),
        "domains": [str(item) for item in obj.get("x_mitre_domains", [])],
        "contributors": [str(item) for item in obj.get("x_mitre_contributors", [])],
        "source": "MITRE ATT&CK Enterprise",
        "source_url": MITRE_ENTERPRISE_URL,
        "mitre_url": first_url(obj),
        "external_references": frontmatter_external_references(obj),
        "generated_by": "attackstack build.py",
        "tags": sorted(dict.fromkeys([*tags, *status_tags(obj)])),
    }
    if extra:
        mapping.update(extra)
    return yaml_block(mapping)


def obsidian_link(folder: str, obj: dict[str, Any], label: str | None = None) -> str:
    file_name = filename_for(obj)
    text = label or f"{first_external_id(obj)} {obj.get('name', '')}".strip()
    return f"[[../{folder}/{file_name}|{text}]]"


def markdown_link(from_file: Path, to_file: Path, label: str) -> str:
    del from_file
    try:
        target = to_file.resolve().relative_to(CURRENT_VAULT.resolve()).with_suffix("").as_posix()
    except ValueError:
        target = to_file.with_suffix("").as_posix()
    return f"[[{target}|{label}]]"


def external_object_link(obj: dict[str, Any], label: str | None = None) -> str:
    text = label or f"{first_external_id(obj)} {obj.get('name', '')}".strip() or str(obj.get("name", "reference"))
    url = first_url(obj)
    if url:
        return f"[{text}]({url})"
    return text


def bullet_lines(lines: list[str], empty: str = "None.") -> str:
    if not lines:
        return empty
    return "\n".join(f"- {line}" for line in lines)


def indented_bullet_lines(items: list[tuple[str, list[str]]], empty: str = "None.") -> str:
    if not items:
        return empty
    lines = []
    for parent, children in items:
        lines.append(f"- {parent}")
        lines.extend(f"  - {child}" for child in children)
    return "\n".join(lines)


def yaml_list(values: list[str]) -> str:
    return ", ".join(json.dumps(value) for value in values)


def optional_section(title: str, body: str) -> str:
    if not body.strip():
        return ""
    return f"## {title}\n\n{body}"


def render_template(name: str, context: dict[str, str]) -> str:
    template = (ROOT / "templates" / name).read_text(encoding="utf-8")
    for key, value in context.items():
        template = template.replace("{{" + key + "}}", value)
    return template


class AttackData:
    def __init__(self, bundle: dict[str, Any]) -> None:
        self.objects = [obj for obj in bundle.get("objects", []) if isinstance(obj, dict)]
        self.by_stix_id = {obj["id"]: obj for obj in self.objects if "id" in obj}
        self.by_mitre_id = {first_external_id(obj): obj for obj in self.objects if first_external_id(obj)}
        self.by_mitre_url = {
            normalize_attack_url(first_url(obj)): obj
            for obj in self.objects
            if first_url(obj).strip()
        }
        self.by_type: dict[str, list[dict[str, Any]]] = defaultdict(list)
        self.relationships_by_source: dict[str, list[dict[str, Any]]] = defaultdict(list)
        self.relationships_by_target: dict[str, list[dict[str, Any]]] = defaultdict(list)
        for obj in self.objects:
            self.by_type[str(obj.get("type", ""))].append(obj)
            if obj.get("type") == "relationship":
                self.relationships_by_source[str(obj.get("source_ref", ""))].append(obj)
                self.relationships_by_target[str(obj.get("target_ref", ""))].append(obj)

    @property
    def tactics(self) -> list[dict[str, Any]]:
        return sorted(
            [obj for obj in self.by_type["x-mitre-tactic"] if is_live(obj)],
            key=lambda obj: first_external_id(obj) or obj.get("name", ""),
        )

    @property
    def techniques(self) -> list[dict[str, Any]]:
        return sorted(
            [obj for obj in self.by_type["attack-pattern"] if is_live(obj)],
            key=lambda obj: first_external_id(obj) or obj.get("name", ""),
        )

    @property
    def tools(self) -> list[dict[str, Any]]:
        return sorted(
            [obj for obj in self.by_type["tool"] if is_live(obj)],
            key=lambda obj: str(obj.get("name", "")).lower(),
        )

    @property
    def data_sources(self) -> list[dict[str, Any]]:
        return sorted(
            # Current Enterprise ATT&CK keeps data-source objects as deprecated
            # STIX records while live data components still reference them.
            [obj for obj in self.by_type["x-mitre-data-source"] if not obj.get("revoked")],
            key=lambda obj: obj.get("name", ""),
        )

    @property
    def data_components(self) -> list[dict[str, Any]]:
        return sorted(
            [obj for obj in self.by_type["x-mitre-data-component"] if is_live(obj)],
            key=lambda obj: obj.get("name", ""),
        )

    def relationship_targets(self, source_id: str, relationship_type: str | None = None) -> list[dict[str, Any]]:
        results = []
        for rel in self.relationships_by_source.get(source_id, []):
            if relationship_type and rel.get("relationship_type") != relationship_type:
                continue
            target = self.by_stix_id.get(str(rel.get("target_ref", "")))
            if target and is_live(target):
                results.append(target)
        return sorted(results, key=lambda obj: first_external_id(obj) or obj.get("name", ""))

    def relationship_sources(self, target_id: str, relationship_type: str | None = None) -> list[dict[str, Any]]:
        results = []
        for rel in self.relationships_by_target.get(target_id, []):
            if relationship_type and rel.get("relationship_type") != relationship_type:
                continue
            source = self.by_stix_id.get(str(rel.get("source_ref", "")))
            if source and is_live(source):
                results.append(source)
        return sorted(results, key=lambda obj: first_external_id(obj) or obj.get("name", ""))

    def tactic_techniques(self, tactic: dict[str, Any]) -> list[dict[str, Any]]:
        shortname = tactic.get("x_mitre_shortname")
        matches = []
        for technique in self.techniques:
            for phase in technique.get("kill_chain_phases", []):
                if phase.get("kill_chain_name") == "mitre-attack" and phase.get("phase_name") == shortname:
                    matches.append(technique)
                    break
        return sorted(matches, key=lambda obj: first_external_id(obj) or obj.get("name", ""))

    def technique_tactics(self, technique: dict[str, Any]) -> list[dict[str, Any]]:
        names = {
            phase.get("phase_name")
            for phase in technique.get("kill_chain_phases", [])
            if phase.get("kill_chain_name") == "mitre-attack"
        }
        return [tactic for tactic in self.tactics if tactic.get("x_mitre_shortname") in names]

    def parent_technique(self, technique: dict[str, Any]) -> dict[str, Any] | None:
        for target in self.relationship_targets(technique["id"], "subtechnique-of"):
            if target.get("type") == "attack-pattern":
                return target
        return None

    def child_techniques(self, technique: dict[str, Any]) -> list[dict[str, Any]]:
        children = []
        for rel in self.relationships_by_target.get(technique["id"], []):
            if rel.get("relationship_type") == "subtechnique-of":
                child = self.by_stix_id.get(str(rel.get("source_ref", "")))
                if child and is_live(child):
                    children.append(child)
        return sorted(children, key=lambda obj: first_external_id(obj) or obj.get("name", ""))

    def detection_strategies(self, technique: dict[str, Any]) -> list[dict[str, Any]]:
        return sorted(
            [
                obj
                for obj in self.relationship_sources(technique["id"], "detects")
                if obj.get("type") == "x-mitre-detection-strategy"
            ],
            key=lambda obj: first_external_id(obj) or obj.get("name", ""),
        )

    def strategy_data_components(self, strategy: dict[str, Any]) -> list[dict[str, Any]]:
        components = []
        seen = set()
        for ref in strategy.get("x_mitre_analytic_refs", []):
            analytic = self.by_stix_id.get(str(ref))
            if not analytic or analytic.get("type") != "x-mitre-analytic" or not is_live(analytic):
                continue
            for log_source in analytic.get("x_mitre_log_source_references", []):
                if not isinstance(log_source, dict):
                    continue
                component_id = str(log_source.get("x_mitre_data_component_ref", ""))
                component = self.by_stix_id.get(component_id)
                if not component or component.get("type") != "x-mitre-data-component" or not is_live(component):
                    continue
                if component["id"] in seen:
                    continue
                seen.add(component["id"])
                components.append(component)
        return sorted(components, key=lambda obj: first_external_id(obj) or obj.get("name", ""))


def technique_tools(data: AttackData, technique: dict[str, Any]) -> list[dict[str, Any]]:
    tool_map: dict[str, dict[str, Any]] = {}
    pending = [technique]
    seen_techniques = set()
    while pending:
        current = pending.pop()
        current_id = str(current.get("id", ""))
        if current_id in seen_techniques:
            continue
        seen_techniques.add(current_id)
        for tool in data.relationship_sources(current_id, "uses"):
            if tool.get("type") == "tool":
                tool_map[tool["id"]] = tool
        pending.extend(data.child_techniques(current))
    return sorted_tools(list(tool_map.values()))


def references(
    obj: dict[str, Any],
    current_file: Path,
    kb: Path,
    data: AttackData,
    cited_sources: set[str] | None = None,
) -> str:
    lines = []
    refs = obj.get("external_references", [])
    if cited_sources:
        refs = [ref for ref in refs if str(ref.get("source_name", "")).strip() in cited_sources]
    self_url = first_url(obj).strip()
    if self_url:
        normalized_self_url = normalize_attack_url(self_url)
        refs = [
            ref
            for ref in refs
            if normalize_attack_url(str(ref.get("url", "")).strip()) != normalized_self_url
        ]
    for ref in refs:
        lines.append(reference_link(current_file, kb, data, ref))
    return bullet_lines(lines)


def workspace_links(vault: Path, generated_file: Path, obj: dict[str, Any], kind: str) -> str:
    del generated_file
    stem = Path(filename_for(obj)).stem
    folder = {
        "tactic": "tactics",
        "tool": "tools",
        "data-source": "data-sources",
        "data-component": "data-components",
    }.get(kind, "techniques")
    target = vault / "ws" / "mitre" / folder / f"{stem}-note.md"
    safe_resolve(target, vault)
    link_path = target.resolve().relative_to(vault.resolve()).with_suffix("").as_posix()
    if target.exists():
        return bullet_lines([f"![[{link_path}|Note]]"])
    return bullet_lines([f"[[{link_path}|Note does not exist, click to create]]"])


def object_link(current_file: Path, target_root: Path, folder: str, obj: dict[str, Any]) -> str:
    target = target_root / folder / filename_for(obj)
    label = object_label(obj)
    return markdown_link(current_file, target, label)


def object_label(obj: dict[str, Any]) -> str:
    if obj.get("type") == "tool":
        return f"{obj.get('name', '')} ({first_external_id(obj)})".strip()
    return f"{first_external_id(obj)} {obj.get('name', '')}".strip()


def technique_tree_lines(current_file: Path, kb: Path, data: AttackData, techniques: list[dict[str, Any]]) -> str:
    technique_ids = {technique["id"] for technique in techniques}
    rows: list[tuple[str, list[str]]] = []
    for technique in techniques:
        parent = data.parent_technique(technique)
        if parent and parent["id"] in technique_ids:
            continue
        children = [child for child in data.child_techniques(technique) if child["id"] in technique_ids]
        rows.append(
            (
                object_link(current_file, kb, "techniques", technique),
                [object_link(current_file, kb, "techniques", child) for child in children],
            )
        )
    return indented_bullet_lines(rows)


def sorted_tools(tools: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return sorted(tools, key=lambda obj: str(obj.get("name", "")).lower())


def technique_relationship_summary(current_file: Path, kb: Path, data: AttackData, technique: dict[str, Any]) -> str:
    tactics = data.technique_tactics(technique)
    parent = data.parent_technique(technique)
    is_subtechnique = bool(technique.get("x_mitre_is_subtechnique"))
    tactic_links = ", ".join(object_link(current_file, kb, "tactics", tactic) for tactic in tactics) or "None"
    technique_target = parent if is_subtechnique and parent else technique
    technique_link = object_link(current_file, kb, "techniques", technique_target)
    return f"**Tactics:** {tactic_links}  \n**Technique:** {technique_link}"


def data_sources_for_technique(data: AttackData, technique: dict[str, Any]) -> list[dict[str, Any]]:
    sources = []
    seen = set()
    for component in data.relationship_sources(technique["id"], "detects"):
        if component.get("type") != "x-mitre-data-component":
            continue
        source = component_source(data, component)
        if source and source["id"] not in seen:
            seen.add(source["id"])
            sources.append(source)
    return sorted(sources, key=lambda obj: str(obj.get("name", "")).lower())


def data_source_tree_lines(
    current_file: Path,
    kb: Path,
    sources: list[dict[str, Any]],
    components_by_source: dict[str, list[dict[str, Any]]],
) -> str:
    rows = []
    for source in sources:
        rows.append(
            (
                object_link(current_file, kb, "data-sources", source),
                [
                    object_link(current_file, kb, "data-components", component)
                    for component in components_by_source.get(source["id"], [])
                ],
            )
        )
    return indented_bullet_lines(rows)


def write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content.rstrip() + "\n", encoding="utf-8")


def write_if_missing(path: Path, content: str) -> None:
    if path.exists():
        return
    write(path, content)


def render_tactics(data: AttackData, vault: Path, kb: Path) -> None:
    for tactic in data.tactics:
        path = kb / "tactics" / filename_for(tactic)
        techniques = data.tactic_techniques(tactic)
        tactic_tag = f"tactic/{tag_slug(str(tactic.get('x_mitre_shortname') or tactic.get('name', '')))}"
        description, cited_sources = render_description(
            str(tactic.get("description", "No description provided.")),
            tactic,
            path,
            kb,
            data,
        )
        write(
            path,
            render_template(
                "tactic.md",
                {
                    "frontmatter": common_frontmatter(
                        tactic,
                        "tactic",
                        ["mitre/attack", "mitre/tactic", tactic_tag],
                        {
                            "shortname": tactic.get("x_mitre_shortname", ""),
                            "technique_count": len(techniques),
                            "techniques": [first_external_id(tech) for tech in techniques],
                        },
                    ),
                    "description": description,
                    "techniques": technique_tree_lines(path, kb, data, techniques),
                    "workspace_links": workspace_links(vault, path, tactic, "tactic"),
                    "references": references(tactic, path, kb, data, cited_sources),
                },
            ),
        )


def render_techniques(data: AttackData, vault: Path, kb: Path) -> None:
    for technique in data.techniques:
        path = kb / "techniques" / filename_for(technique)
        tactic_objs = data.technique_tactics(technique)
        children = [object_link(path, kb, "techniques", child) for child in data.child_techniques(technique)]
        parent = data.parent_technique(technique)
        if parent and parent.get("id") == technique.get("id"):
            parent = None
        detection_strategies = data.detection_strategies(technique)
        tool_objs = technique_tools(data, technique)
        tool_links = [object_link(path, kb, "tools", tool) for tool in tool_objs]
        component_map = {}
        for strategy in detection_strategies:
            for component in data.strategy_data_components(strategy):
                component_map[component["id"]] = component
        component_objs = sorted(component_map.values(), key=lambda obj: first_external_id(obj) or obj.get("name", ""))
        component_links = [object_link(path, kb, "data-components", comp) for comp in component_objs]
        detection_links = [external_object_link(strategy) for strategy in detection_strategies]
        source_objs = data_sources_for_technique(data, technique)
        platforms = [str(item) for item in technique.get("x_mitre_platforms", [])]
        impact_types = [str(item) for item in technique.get("x_mitre_impact_type", [])]
        page_type = "subtechnique" if technique.get("x_mitre_is_subtechnique") else "technique"
        tactic_tags = [f"tactic/{tag_slug(str(tactic.get('x_mitre_shortname') or tactic.get('name', '')))}" for tactic in tactic_objs]
        cia_tags = []
        if "Availability" in impact_types:
            cia_tags.append("cia/availablity")
        if "Integrity" in impact_types:
            cia_tags.append("cia/integrity")
        description, cited_sources = render_description(
            str(technique.get("description", "No description provided.")),
            technique,
            path,
            kb,
            data,
        )
        write(
            path,
            render_template(
                "technique.md",
                {
                    "frontmatter": common_frontmatter(
                        technique,
                        page_type,
                        [
                            "mitre/attack",
                            "mitre/subtechnique" if page_type == "subtechnique" else "mitre/technique",
                            *tactic_tags,
                            *cia_tags,
                            *platform_tags(platforms),
                        ],
                        {
                            "is_subtechnique": page_type == "subtechnique",
                            "parent_technique": first_external_id(parent) if parent else "",
                            "tactics": [first_external_id(tactic) for tactic in tactic_objs],
                            "platforms": platforms,
                            "x_mitre_impact_type": impact_types,
                            "data_sources": [first_external_id(source) for source in source_objs],
                            "data_components": [first_external_id(component) for component in component_objs],
                            "tools": [first_external_id(tool) for tool in tool_objs],
                        },
                    ),
                    "description": description,
                    "relationship_summary": technique_relationship_summary(path, kb, data, technique),
                    "subtechniques": bullet_lines(children),
                    "tools": bullet_lines(tool_links),
                    "detection_section": optional_section("Detection", bullet_lines(detection_links, empty="")),
                    "data_components_section": optional_section("Data Components", bullet_lines(component_links, empty="")),
                    "workspace_links": workspace_links(vault, path, technique, "technique"),
                    "references": references(technique, path, kb, data, cited_sources),
                },
            ),
        )


def render_tools(data: AttackData, vault: Path, kb: Path) -> None:
    for tool in data.tools:
        path = kb / "tools" / filename_for(tool)
        techniques = [
            tech
            for tech in data.relationship_targets(tool["id"], "uses")
            if tech.get("type") == "attack-pattern"
        ]
        platforms = [str(item) for item in tool.get("x_mitre_platforms", [])]
        description, cited_sources = render_description(
            str(tool.get("description", "No description provided.")),
            tool,
            path,
            kb,
            data,
        )
        write(
            path,
            render_template(
                "tool.md",
                {
                    "frontmatter": common_frontmatter(
                        tool,
                        "tool",
                        ["mitre/attack", "mitre/tool", *platform_tags(platforms)],
                        {
                            "aliases": [str(item) for item in tool.get("x_mitre_aliases", [])],
                            "platforms": platforms,
                            "techniques": [first_external_id(tech) for tech in techniques],
                        },
                    ),
                    "description": description,
                    "techniques": technique_tree_lines(path, kb, data, techniques),
                    "workspace_links": workspace_links(vault, path, tool, "tool"),
                    "references": references(tool, path, kb, data, cited_sources),
                },
            ),
        )


def component_source(data: AttackData, component: dict[str, Any]) -> dict[str, Any] | None:
    source_ref = component.get("x_mitre_data_source_ref")
    if source_ref:
        source = data.by_stix_id.get(str(source_ref))
        if source and not source.get("revoked"):
            return source
    for target in data.relationship_targets(component["id"]):
        if target.get("type") == "x-mitre-data-source":
            return target
    for source in data.relationship_sources(component["id"]):
        if source.get("type") == "x-mitre-data-source":
            return source
    return None


def render_data(data: AttackData, vault: Path, kb: Path) -> None:
    components_by_source: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for component in data.data_components:
        source = component_source(data, component)
        if source:
            components_by_source[source["id"]].append(component)

    for source in data.data_sources:
        path = kb / "data-sources" / filename_for(source)
        component_objs = components_by_source.get(source["id"], [])
        components = [object_link(path, kb, "data-components", comp) for comp in component_objs]
        description, cited_sources = render_description(
            str(source.get("description", "No description provided.")),
            source,
            path,
            kb,
            data,
        )
        write(
            path,
            render_template(
                "data_source.md",
                {
                    "frontmatter": common_frontmatter(
                        source,
                        "data-source",
                        ["mitre/attack", "mitre/data-source"],
                        {
                            "data_components": [
                                first_external_id(component)
                                for component in components_by_source.get(source["id"], [])
                            ],
                        },
                    ),
                    "description": description,
                    "data_components": indented_bullet_lines([(object_label(source), components)]),
                    "workspace_links": workspace_links(vault, path, source, "data-source"),
                    "references": references(source, path, kb, data, cited_sources),
                },
            ),
        )

    for component in data.data_components:
        path = kb / "data-components" / filename_for(component)
        source = component_source(data, component)
        source_text = object_link(path, kb, "data-sources", source) if source else "None."
        techniques = [
            tech
            for tech in data.relationship_targets(component["id"], "detects")
            if tech.get("type") == "attack-pattern"
        ]
        description, cited_sources = render_description(
            str(component.get("description", "No description provided.")),
            component,
            path,
            kb,
            data,
        )
        write(
            path,
            render_template(
                "data_component.md",
                {
                    "frontmatter": common_frontmatter(
                        component,
                        "data-component",
                        ["mitre/attack", "mitre/data-component"],
                        {
                            "data_source": first_external_id(source) if source else "",
                            "detects": [first_external_id(tech) for tech in techniques],
                        },
                    ),
                    "description": description,
                    "data_source": source_text,
                    "techniques": technique_tree_lines(path, kb, data, techniques),
                    "workspace_links": workspace_links(vault, path, component, "data-component"),
                    "references": references(component, path, kb, data, cited_sources),
                },
            ),
        )


def render_schema(data: AttackData, cache: Path, kb: Path) -> None:
    lines = ["# Enterprise ATT&CK JSON Schema Summary", ""]
    for obj_type in sorted(data.by_type):
        fields = sorted({field for obj in data.by_type[obj_type] for field in obj})
        lines.extend([f"## {obj_type}", "", "Fields observed:", ""])
        lines.extend(f"- {field}" for field in fields)
        lines.append("")
    content = "\n".join(lines)
    write(cache / "schema" / "enterprise-attack-schema.md", content)
    write(kb / "indexes" / "json-schema.md", content)


def render_indexes(data: AttackData, kb: Path) -> None:
    components_by_source: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for component in data.data_components:
        source = component_source(data, component)
        if source:
            components_by_source[source["id"]].append(component)

    root_index = kb / "index.md"
    counts = [
        f"Tactics: {len(data.tactics)}",
        f"Techniques and subtechniques: {len(data.techniques)}",
        f"Tools: {len(data.tools)}",
        f"Data sources: {len(data.data_sources)}",
        f"Data components: {len(data.data_components)}",
    ]
    write(
        root_index,
        "# MITRE ATT&CK Enterprise\n\n"
        + bullet_lines(
            [
                "[[kb/mitre/tactics/index|Tactics]]",
                "[[kb/mitre/techniques/index|Techniques]]",
                "[[kb/mitre/tools/index|Tools]]",
                "[[kb/mitre/data-sources/index|Data Sources]]",
                "[[kb/mitre/data-components/index|Data Components]]",
                "[[kb/mitre/indexes/index|Indexes]]",
            ]
        )
        + "\n\n## Counts\n\n"
        + bullet_lines(counts),
    )
    write(kb / "tactics" / "index.md", "# Tactics\n\n" + bullet_lines([object_link(kb / "tactics" / "index.md", kb, "tactics", obj) for obj in data.tactics]))
    write(kb / "techniques" / "index.md", "# Techniques\n\n" + technique_tree_lines(kb / "techniques" / "index.md", kb, data, data.techniques))
    write(kb / "tools" / "index.md", "# Tools\n\n" + bullet_lines([object_link(kb / "tools" / "index.md", kb, "tools", obj) for obj in data.tools]))
    write(kb / "data-sources" / "index.md", "# Data Sources\n\n" + data_source_tree_lines(kb / "data-sources" / "index.md", kb, data.data_sources, components_by_source))
    write(kb / "data-components" / "index.md", "# Data Components\n\n" + bullet_lines([object_link(kb / "data-components" / "index.md", kb, "data-components", obj) for obj in data.data_components]))
    write(kb / "indexes" / "index.md", "# Indexes\n\n" + bullet_lines(["[[kb/mitre/indexes/json-schema|JSON schema]]"]))


def render_readmes(vault: Path) -> None:
    write(
        vault / "index.md",
        "# Attack Stack\n\n"
        + bullet_lines(
            [
                "[[kb/mitre/index|MITRE ATT&CK Enterprise]]",
                "[[kb/mitre/tactics/index|Tactics]]",
                "[[kb/mitre/techniques/index|Techniques]]",
                "[[kb/mitre/tools/index|Tools]]",
                "[[kb/mitre/data-sources/index|Data Sources]]",
                "[[kb/mitre/data-components/index|Data Components]]",
            ]
        ),
    )
    write(
        ROOT / "README.md",
        """# attackstack

Static, rebuildable MITRE ATT&CK Enterprise Obsidian vault.

Generated knowledge-base content is written to `vault/kb/mitre/`. Manual workspace notes live under `vault/ws/mitre/` and are preserved by normal rebuilds.

## Build

```bash
python build.py
```

Useful flags:

```bash
python build.py --verbose
python build.py --force-download
python build.py --no-download
python build.py --vault-path vault
python build.py --cache-path .cache
python build.py --log-path logs/build.log
```

The builder downloads MITRE Enterprise ATT&CK STIX JSON into `.cache/enterprise-attack.json` unless a cached copy already exists. Use `--no-download` for repeatable local rebuilds from cache, or `--force-download` to refresh MITRE data.

Logs are written to `logs/build.log`; first-run design decisions are written to `logs/decisions.log`.

## Generated Vault

The generated MITRE vault lives under:

```text
vault/kb/mitre/
├── index.md
├── tactics/
│   └── index.md
├── techniques/
│   └── index.md
├── tools/
│   └── index.md
├── data-sources/
│   └── index.md
├── data-components/
│   └── index.md
└── indexes/
    ├── index.md
    └── json-schema.md
```

Every rebuild deletes and recreates `vault/kb/mitre/`. It does not delete existing workspace notes.

The vault root also gets `vault/index.md`, which links to the MITRE overview and each generated section.

## Workspace Notes

Workspace folders mirror the generated MITRE categories:

```text
vault/ws/mitre/
├── tactics/
├── techniques/
├── tools/
├── data-sources/
├── data-components/
└── indexes/
```

Generated pages include one workspace note link near the top of the page, before the first heading.

If the workspace note exists, it is embedded:

```markdown
- ![[ws/mitre/techniques/T1053.005-scheduled-task-note|Note]]
```

If the note is missing, the page renders a creation link:

```markdown
- [[ws/mitre/techniques/T1059-command-and-scripting-interpreter-note|Note does not exist, click to create]]
```

## Links

Internal vault links use Obsidian wiki-link syntax with vault-root paths:

```markdown
[[kb/mitre/techniques/T1059-command-and-scripting-interpreter|T1059 Command and Scripting Interpreter]]
[[kb/mitre/tools/certutil_s0160|certutil (S0160)]]
```

External MITRE and reference URLs remain normal markdown links.

## Page Naming

Tactics, techniques, data sources, and data components use MITRE ID first:

```text
TA0002-execution.md
T1059-command-and-scripting-interpreter.md
T1059.001-powershell.md
DS0022-file.md
DC0009-process-creation.md
```

Tools use name first, then MITRE software ID:

```text
certutil_s0160.md
empire_s0363.md
donut_s0695.md
```

Tool links are displayed as `Name (S0123)` and are ordered alphabetically by tool name.

## Front Matter

Generated pages move MITRE metadata into YAML front matter. Common fields include:

```yaml
title:
mitre_id:
type:
stix_id:
created:
modified:
version:
domains:
contributors:
source:
source_url:
mitre_url:
external_references:
generated_by:
tags:
```

`external_references` is normalized to a compact list of `source_name`, `external_id`, and `url` values. The full ATT&CK description stays in the page body rather than front matter.

Technique and subtechnique pages also include:

```yaml
is_subtechnique:
parent_technique:
tactics:
platforms:
data_sources:
data_components:
tools:
```

Tool pages include:

```yaml
aliases:
platforms:
techniques:
```

Data-source and data-component pages include relationship metadata such as `data_components`, `data_source`, and `detects`.

Tags are lowercase and slugged for filtering, while raw MITRE values keep MITRE casing in structured fields.

## Page Body

Generated object pages do not include a duplicate title heading, summary heading, or MITRE metadata section. They start with the MITRE description, then the workspace note link, then relationship sections such as tools, detection, data components, and references.

Technique pages include a compact relationship summary after the description:

```markdown
**Tactics:** [[kb/mitre/tactics/TA0002-execution|TA0002 Execution]]
**Technique:** [[kb/mitre/techniques/T1059-command-and-scripting-interpreter|T1059 Command and Scripting Interpreter]]
```

Subtechniques remain separate pages, but indexes and relationship lists nest subtechniques under their parent techniques.

## Indexes

The build generates focused folder indexes:

```text
vault/kb/mitre/tactics/index.md
vault/kb/mitre/techniques/index.md
vault/kb/mitre/tools/index.md
vault/kb/mitre/data-sources/index.md
vault/kb/mitre/data-components/index.md
```

## Templates

Templates live in `templates/`. Edit those files to change generated page body layout. Front matter is generated in Python so structured list values remain valid YAML.

## Safety

Out of scope for this project: malware, groups, campaigns, MITRE Defend, HackTricks, Hacker Recipes, PATT, and IATT.

This is a documentation generator only. It does not execute commands from notes, run offensive procedures, fetch arbitrary URLs from note content, evaluate embedded code blocks, generate payloads, handle credentials, or perform scanning.
""",
    )
    write(
        vault / "README.md",
        """# ATT&CK Vault

This Obsidian vault contains generated MITRE ATT&CK Enterprise knowledge-base pages and manual workspace notes.

- `kb/mitre/` is generated and replaced on every build.
- `ws/` is manual and is never deleted by the build.

Workspace note links point to matching files under `ws/mitre/`.
""",
    )


def write_decision_log(log_dir: Path) -> None:
    path = log_dir / "decisions.log"
    if path.exists():
        return
    decisions = [
        "Use raw MITRE STIX JSON directly instead of mitreattack-python.",
        "Generated content lives under vault/kb/mitre.",
        "Manual notes live under vault/ws and are never overwritten.",
        "Workspace note folders mirror generated ATT&CK categories where useful.",
        "Malware, groups, campaigns, Defend, and external offensive sources are out of scope for phase 1.",
        "The build is a documentation generator and does not execute procedures from notes.",
    ]
    write(path, "\n".join(f"[{now()}] {decision}" for decision in decisions))


def rebuild_kb(vault: Path) -> Path:
    kb = vault / GENERATED_REL
    safe_resolve(kb, vault)
    if kb.exists():
        shutil.rmtree(kb)
    for folder in ["tactics", "techniques", "tools", "data-sources", "data-components", "indexes"]:
        (kb / folder).mkdir(parents=True, exist_ok=True)
    return kb


def build() -> None:
    global CURRENT_VAULT
    args = parse_args()
    vault = project_path(args.vault_path)
    CURRENT_VAULT = vault
    cache = project_path(args.cache_path)
    log_path = project_path(args.log_path)
    logger = Logger(log_path, args.verbose)
    logger.info("Starting build")
    ensure_project_dirs(vault, cache, log_path)

    bundle = load_or_download_stix(cache, args.force_download, args.no_download, logger)
    data = AttackData(bundle)
    logger.info(f"Parsed {len(data.tactics)} tactics")
    logger.info(f"Parsed {len(data.techniques)} techniques")
    logger.info(f"Parsed {len(data.tools)} tools")
    logger.info(f"Parsed {len(data.data_sources)} data sources")
    logger.info(f"Parsed {len(data.data_components)} data components")

    kb = rebuild_kb(vault)
    render_tactics(data, vault, kb)
    render_techniques(data, vault, kb)
    render_tools(data, vault, kb)
    render_data(data, vault, kb)
    render_indexes(data, kb)
    render_schema(data, cache, kb)
    render_readmes(vault)
    write_decision_log(log_path.parent)
    logger.info("Build complete")


if __name__ == "__main__":
    try:
        build()
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise SystemExit(1)
