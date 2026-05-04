import json
from pathlib import Path

from attackstack.models import SourceRecord
from attackstack.reports import ReportCollector, ReportWriter


def make_source_record(tmp_path: Path) -> SourceRecord:
    return SourceRecord(
        name="MITRE ATT&CK Enterprise",
        url="https://example.invalid/enterprise-attack.json",
        local_path=tmp_path / ".cache" / "mitre" / "enterprise-attack.json",
        version="19.0",
        retrieved_at="2026-05-03T08:00:00+00:00",
        sha256="a" * 64,
    )


def test_report_collector_build_manifest_contains_expected_fields(tmp_path: Path) -> None:
    collector = ReportCollector(build_started_at="start")
    collector.enabled_modules.extend(["mitre"])
    collector.generated_files.append("vault/kb/mitre/index.md")
    collector.generated_dirs.append("vault/kb/mitre")
    collector.workspace_dirs.append("vault/ws/mitre")
    collector.gitkeep_files.append("vault/ws/mitre/.gitkeep")
    collector.add_source_record("mitre", make_source_record(tmp_path))
    collector.add_warning("cache reused")
    collector.finish("finish")

    manifest = collector.to_build_manifest()

    assert manifest["build_started_at"] == "start"
    assert manifest["build_finished_at"] == "finish"
    assert manifest["generated_files"] == ["vault/kb/mitre/index.md"]
    assert manifest["workspace_dirs"] == ["vault/ws/mitre"]
    assert manifest["source_hashes"] == {"mitre": "a" * 64}
    assert manifest["modules"] == ["mitre"]
    assert manifest["warnings"] == ["cache reused"]


def test_report_writer_writes_json_and_markdown_reports(tmp_path: Path) -> None:
    collector = ReportCollector(build_started_at="start")
    collector.enabled_modules.extend(["mitre"])
    collector.generated_files.append("vault/kb/index.md")
    collector.indexes_generated.append("vault/kb/index.md")
    collector.workspace_dirs.append("vault/ws/mitre")
    collector.gitkeep_files.append("vault/ws/mitre/.gitkeep")
    collector.add_source_record("mitre", make_source_record(tmp_path))
    collector.add_unsafe_html_stripped("mitre:technique:T1059", ["Removed unsafe <script>."])
    collector.add_error("example error")
    collector.finish("finish")

    writer = ReportWriter(tmp_path / "logs")
    writer.write_all(collector)

    expected_files = {
        "build-report.md",
        "build-report.json",
        "source-provenance.md",
        "source-provenance.json",
        "security-report.md",
        "security-report.json",
        "last-build-manifest.json",
    }
    assert expected_files == {path.name for path in (tmp_path / "logs").iterdir()}

    build_report = json.loads((tmp_path / "logs" / "build-report.json").read_text(encoding="utf-8"))
    assert build_report["enabled_modules"] == ["mitre"]
    assert build_report["pages_generated"] == 1
    assert build_report["error_count"] == 1

    source_report = json.loads(
        (tmp_path / "logs" / "source-provenance.json").read_text(encoding="utf-8")
    )
    assert source_report["sources"][0]["name"] == "MITRE ATT&CK Enterprise"

    security_report = json.loads(
        (tmp_path / "logs" / "security-report.json").read_text(encoding="utf-8")
    )
    assert security_report["unsafe_html_stripped"][0]["object_id"] == "mitre:technique:T1059"
    assert "# Build Report" in (tmp_path / "logs" / "build-report.md").read_text(
        encoding="utf-8"
    )


def test_report_writer_finishes_unfinished_collector(tmp_path: Path) -> None:
    collector = ReportCollector()

    ReportWriter(tmp_path / "logs").write_all(collector)

    manifest = json.loads(
        (tmp_path / "logs" / "last-build-manifest.json").read_text(encoding="utf-8")
    )
    assert manifest["build_started_at"]
    assert manifest["build_finished_at"]
