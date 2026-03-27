from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Callable

from tests.smokes.steps import chart, helm, kubeconform, render, system

SCENARIO_ALIASES = {
    "schema-invalid-missing-name": "schema-invalid-list-contract",
}


@dataclass
class SmokeContext:
    repo_root: Path
    workdir: Path
    chart_dir: Path
    render_dir: Path
    release_name: str
    namespace: str
    kube_version: str
    kubeconform_bin: str
    schema_location: str
    skip_kinds: str

    @property
    def example_values(self) -> Path:
        return self.repo_root / "values.yaml.example"

    @property
    def rendering_contract_values(self) -> Path:
        return self.repo_root / "tests" / "smokes" / "fixtures" / "rendering-contract.values.yaml"

    @property
    def invalid_list_contract_values(self) -> Path:
        return (
            self.repo_root
            / "tests"
            / "smokes"
            / "fixtures"
            / "invalid-list-contract.values.yaml"
        )

    @property
    def null_override_values(self) -> Path:
        return self.repo_root / "tests" / "smokes" / "fixtures" / "null-override.values.yaml"


def check_default_empty(context: SmokeContext) -> None:
    helm.lint(context.chart_dir, workdir=context.workdir)
    output_path = context.render_dir / "default-empty.yaml"
    helm.template(
        context.chart_dir,
        release_name=context.release_name,
        namespace=context.namespace,
        output_path=output_path,
        workdir=context.workdir,
    )
    documents = render.load_documents(output_path)
    render.assert_doc_count(documents, 0)


def check_schema_invalid_list_contract(context: SmokeContext) -> None:
    result = helm.lint(
        context.chart_dir,
        values_file=context.invalid_list_contract_values,
        workdir=context.workdir,
        check=False,
    )
    if result.returncode == 0:
        raise system.TestFailure(
            "helm lint unexpectedly succeeded for legacy list-based values"
        )

    combined_output = f"{result.stdout}\n{result.stderr}"
    if "array" not in combined_output or "object" not in combined_output:
        raise system.TestFailure(
            "helm lint failed for legacy list-based values, but the error does not mention the object-vs-array contract mismatch"
        )


def check_rendering_contract(context: SmokeContext) -> None:
    helm.lint(
        context.chart_dir,
        values_file=context.rendering_contract_values,
        workdir=context.workdir,
    )
    output_path = context.render_dir / "rendering-contract.yaml"
    helm.template(
        context.chart_dir,
        release_name=context.release_name,
        namespace=context.namespace,
        values_file=context.rendering_contract_values,
        output_path=output_path,
        workdir=context.workdir,
    )

    documents = render.load_documents(output_path)
    render.assert_doc_count(documents, 2)

    vmalert = render.select_document(documents, kind="VMAlert", name="merged-vmalert")
    render.assert_path(vmalert, "apiVersion", "example.net/v1alpha1")
    render.assert_path(vmalert, "metadata.namespace", context.namespace)
    render.assert_path(
        vmalert,
        "metadata.labels[app.kubernetes.io/name]",
        "victoria-platform",
    )
    render.assert_path(vmalert, "metadata.labels.platform", "victoria-metrics")
    render.assert_path(vmalert, "metadata.labels.component", "vmalert")
    render.assert_path(vmalert, "metadata.labels.tier", "critical")
    render.assert_path(vmalert, "metadata.annotations.team", "observability")
    render.assert_path(vmalert, "metadata.annotations.note", "primary")
    render.assert_path(
        vmalert, "spec.datasource.url", "http://vmselect.monitoring.svc:8429"
    )

    vmrule = render.select_document(documents, kind="VMRule", name="tenant-rules")
    render.assert_path(vmrule, "apiVersion", "operator.victoriametrics.com/v1alpha1")
    render.assert_path(vmrule, "metadata.namespace", "tenant-observability")
    render.assert_path(
        vmrule,
        "metadata.labels[app.kubernetes.io/name]",
        "victoria-platform",
    )
    render.assert_path(vmrule, "metadata.labels.component", "vmrule")
    render.assert_path(vmrule, "metadata.labels.tier", "common")
    render.assert_path(vmrule, "metadata.annotations.team", "observability")
    render.assert_path(vmrule, "metadata.annotations.note", "tenant")
    render.assert_path(vmrule, "spec.groups[0].name", "tenant.rules")


def check_null_override(context: SmokeContext) -> None:
    helm.lint(
        context.chart_dir,
        values_file=context.example_values,
        values_files=[context.null_override_values],
        workdir=context.workdir,
    )
    output_path = context.render_dir / "null-override.yaml"
    helm.template(
        context.chart_dir,
        release_name=context.release_name,
        namespace=context.namespace,
        values_file=context.example_values,
        values_files=[context.null_override_values],
        output_path=output_path,
        workdir=context.workdir,
    )

    documents = render.load_documents(output_path)
    render.assert_doc_count(documents, 6)
    render.assert_kinds(
        documents,
        {
            "VMAlert",
            "VMProbe",
            "VMRule",
            "VMScrapeConfig",
            "VMServiceScrape",
            "VMStaticScrape",
        },
    )

    vmalert = render.select_document(documents, kind="VMAlert", name="tenant-alerts")
    render.assert_path(
        vmalert, "spec.notifiers[0].url", "http://alertmanager-tenant.monitoring.svc:9093"
    )

def check_example_render(context: SmokeContext) -> None:
    helm.lint(
        context.chart_dir,
        values_file=context.example_values,
        workdir=context.workdir,
    )
    output_path = context.render_dir / "example-render.yaml"
    helm.template(
        context.chart_dir,
        release_name=context.release_name,
        namespace=context.namespace,
        values_file=context.example_values,
        output_path=output_path,
        workdir=context.workdir,
    )

    documents = render.load_documents(output_path)
    render.assert_doc_count(documents, 7)
    render.assert_kinds(
        documents,
        {
            "VMAlert",
            "VMProbe",
            "VMRule",
            "VMScrapeConfig",
            "VMServiceScrape",
            "VMStaticScrape",
        },
    )

    vmalert = render.select_document(documents, kind="VMAlert", name="tenant-alerts")
    render.assert_path(
        vmalert, "spec.notifiers[0].url", "http://alertmanager-tenant.monitoring.svc:9093"
    )

    vmprobe = render.select_document(documents, kind="VMProbe", name="blackbox-http")
    render.assert_path(
        vmprobe,
        "spec.targets.staticConfig.targets[1]",
        "https://api.example.com/ready",
    )

    vmrule = render.select_document(documents, kind="VMRule", name="platform-rules")
    render.assert_path(vmrule, "spec.groups[0].rules[1].alert", "InstanceDown")

    scrape_config = render.select_document(
        documents, kind="VMScrapeConfig", name="external-targets"
    )
    render.assert_path(
        scrape_config, "spec.staticConfigs[0].targets[0]", "api.internal.example.com:443"
    )

    service_scrape = render.select_document(
        documents, kind="VMServiceScrape", name="payments-service"
    )
    render.assert_path(service_scrape, "spec.endpoints[0].port", "http-metrics")

    static_scrape = render.select_document(
        documents, kind="VMStaticScrape", name="edge-static"
    )
    render.assert_path(
        static_scrape, "spec.targetEndpoints[0].targets[1]", "edge-02.example.net:8428"
    )


def check_example_kubeconform(context: SmokeContext) -> None:
    output_path = context.render_dir / "example-kubeconform.yaml"
    helm.template(
        context.chart_dir,
        release_name=context.release_name,
        namespace=context.namespace,
        values_file=context.example_values,
        output_path=output_path,
        workdir=context.workdir,
    )
    kubeconform.validate(
        manifest_path=output_path,
        kube_version=context.kube_version,
        kubeconform_bin=context.kubeconform_bin,
        schema_location=context.schema_location,
        skip_kinds=context.skip_kinds,
    )


SCENARIOS: list[tuple[str, Callable[[SmokeContext], None]]] = [
    ("default-empty", check_default_empty),
    ("schema-invalid-list-contract", check_schema_invalid_list_contract),
    ("rendering-contract", check_rendering_contract),
    ("null-override", check_null_override),
    ("example-render", check_example_render),
    ("example-kubeconform", check_example_kubeconform),
]


def run_smoke_suite(args) -> int:
    scenario_map = dict(SCENARIOS)
    requested = args.scenario or ["all"]
    if "all" in requested:
        selected = [name for name, _ in SCENARIOS]
    else:
        selected = [SCENARIO_ALIASES.get(name, name) for name in requested]

    deduped_selected: list[str] = []
    for name in selected:
        if name not in deduped_selected:
            deduped_selected.append(name)

    repo_root = Path(args.chart_dir).resolve()
    workdir, chart_dir = chart.stage_chart(repo_root, args.workdir)
    context = SmokeContext(
        repo_root=repo_root,
        workdir=workdir,
        chart_dir=chart_dir,
        render_dir=workdir / "rendered",
        release_name=args.release_name,
        namespace=args.namespace,
        kube_version=args.kube_version,
        kubeconform_bin=args.kubeconform_bin,
        schema_location=args.schema_location,
        skip_kinds=args.skip_kinds,
    )
    context.render_dir.mkdir(parents=True, exist_ok=True)

    failures: list[tuple[str, str]] = []
    try:
        for name in deduped_selected:
            system.log(f"=== scenario: {name} ===")
            try:
                scenario_map[name](context)
            except Exception as exc:
                failures.append((name, str(exc)))
                system.log(f"FAILED: {name}: {exc}")
            else:
                system.log(f"PASSED: {name}")
    finally:
        if args.keep_workdir:
            system.log(f"workdir kept at {workdir}")
        else:
            chart.cleanup(workdir)

    if failures:
        system.log("=== summary: failures ===")
        for name, message in failures:
            system.log(f"- {name}: {message}")
        return 1

    system.log("=== summary: all smoke scenarios passed ===")
    return 0
