# NUC Victoria Metrics

Helm chart for rendering VictoriaMetrics Operator custom resources from declarative values.

The chart does not install the VictoriaMetrics Operator or its CRDs. It only renders custom resources that the target cluster already serves.

## Quick Start

Render the example configuration:

```bash
helm template nuc-victoria-metrics . -f values.yaml.example
```

Install the chart:

```bash
helm install nuc-victoria-metrics . \
  --namespace observability \
  --create-namespace \
  -f values.yaml.example
```

Install the local README generator hook:

```bash
pre-commit install
pre-commit install-hooks
```

## Supported Resources

The chart can render these VictoriaMetrics Operator kinds:

- `VMAlert`
- `VMProbe`
- `VMRule`
- `VMScrapeConfig`
- `VMServiceScrape`
- `VMStaticScrape`

All currently supported kinds are namespaced.

## Values Model

Each top-level list in [values.yaml](values.yaml) maps to one resource kind:

- `vmAlerts`
- `vmProbes`
- `vmRules`
- `vmScrapeConfigs`
- `vmServiceScrapes`
- `vmStaticScrapes`

Every list item uses the same generic contract:

| Field | Required | Description |
|-------|----------|-------------|
| `name` | yes | Resource name. |
| `namespace` | no | Namespace for the resource. Defaults to the Helm release namespace. |
| `labels` | no | Labels merged on top of built-in chart labels and `commonLabels`. |
| `annotations` | no | Annotations merged on top of `commonAnnotations`. |
| `apiVersion` | no | Per-resource API version override. |
| `spec` | no | Raw resource spec rendered as-is. |
| `status` | no | Optional raw status block. Usually not managed through Helm in production. |

Global controls:

- `nameOverride`
- `commonLabels`
- `commonAnnotations`
- `apiVersions.*`

The value contract is validated by [values.schema.json](values.schema.json).

## Helm Values

This section is generated from [values.docs.yaml](values.docs.yaml) by `helm-docs`. Edit [values.docs.yaml](values.docs.yaml) comments when the public values contract changes, keep [values.yaml](values.yaml) runtime defaults minimal, and run `pre-commit run helm-docs --all-files` or `make docs` to refresh the README.

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| apiVersions | object | `{"vmAlert":"operator.victoriametrics.com/v1beta1","vmProbe":"operator.victoriametrics.com/v1beta1","vmRule":"operator.victoriametrics.com/v1beta1","vmScrapeConfig":"operator.victoriametrics.com/v1beta1","vmServiceScrape":"operator.victoriametrics.com/v1beta1","vmStaticScrape":"operator.victoriametrics.com/v1beta1"}` | Default apiVersion overrides per supported VictoriaMetrics Operator kind. |
| apiVersions.vmAlert | string | `"operator.victoriametrics.com/v1beta1"` | Default apiVersion for VMAlert resources. |
| apiVersions.vmProbe | string | `"operator.victoriametrics.com/v1beta1"` | Default apiVersion for VMProbe resources. |
| apiVersions.vmRule | string | `"operator.victoriametrics.com/v1beta1"` | Default apiVersion for VMRule resources. |
| apiVersions.vmScrapeConfig | string | `"operator.victoriametrics.com/v1beta1"` | Default apiVersion for VMScrapeConfig resources. |
| apiVersions.vmServiceScrape | string | `"operator.victoriametrics.com/v1beta1"` | Default apiVersion for VMServiceScrape resources. |
| apiVersions.vmStaticScrape | string | `"operator.victoriametrics.com/v1beta1"` | Default apiVersion for VMStaticScrape resources. |
| commonAnnotations | object | `{}` | Extra annotations applied to every rendered resource. |
| commonLabels | object | `{}` | Extra labels applied to every rendered resource. |
| nameOverride | string | `""` | Override the default chart label name if needed. |
| vmAlerts | list | [] | VMAlert resources to render. |
| vmAlerts[0].annotations | object | {} | Resource-specific annotations merged with chart annotations. |
| vmAlerts[0].apiVersion | string | .Values.apiVersions.vmAlert | Optional apiVersion override for this resource. |
| vmAlerts[0].labels | object | {} | Resource-specific labels merged with chart labels. |
| vmAlerts[0].name | string | required | Resource name. |
| vmAlerts[0].namespace | string | .Release.Namespace | Namespace for the resource. Defaults to the release namespace. |
| vmAlerts[0].spec | object | {} | Raw VMAlert spec rendered as-is. |
| vmAlerts[0].status | object | not set | Optional raw resource status rendered as-is. |
| vmProbes | list | [] | VMProbe resources to render. |
| vmProbes[0].annotations | object | {} | Resource-specific annotations merged with chart annotations. |
| vmProbes[0].apiVersion | string | .Values.apiVersions.vmProbe | Optional apiVersion override for this resource. |
| vmProbes[0].labels | object | {} | Resource-specific labels merged with chart labels. |
| vmProbes[0].name | string | required | Resource name. |
| vmProbes[0].namespace | string | .Release.Namespace | Namespace for the resource. Defaults to the release namespace. |
| vmProbes[0].spec | object | {} | Raw VMProbe spec rendered as-is. |
| vmProbes[0].status | object | not set | Optional raw resource status rendered as-is. |
| vmRules | list | [] | VMRule resources to render. |
| vmRules[0].annotations | object | {} | Resource-specific annotations merged with chart annotations. |
| vmRules[0].apiVersion | string | .Values.apiVersions.vmRule | Optional apiVersion override for this resource. |
| vmRules[0].labels | object | {} | Resource-specific labels merged with chart labels. |
| vmRules[0].name | string | required | Resource name. |
| vmRules[0].namespace | string | .Release.Namespace | Namespace for the resource. Defaults to the release namespace. |
| vmRules[0].spec | object | {} | Raw VMRule spec rendered as-is. |
| vmRules[0].status | object | not set | Optional raw resource status rendered as-is. |
| vmScrapeConfigs | list | [] | VMScrapeConfig resources to render. |
| vmScrapeConfigs[0].annotations | object | {} | Resource-specific annotations merged with chart annotations. |
| vmScrapeConfigs[0].apiVersion | string | .Values.apiVersions.vmScrapeConfig | Optional apiVersion override for this resource. |
| vmScrapeConfigs[0].labels | object | {} | Resource-specific labels merged with chart labels. |
| vmScrapeConfigs[0].name | string | required | Resource name. |
| vmScrapeConfigs[0].namespace | string | .Release.Namespace | Namespace for the resource. Defaults to the release namespace. |
| vmScrapeConfigs[0].spec | object | {} | Raw VMScrapeConfig spec rendered as-is. |
| vmScrapeConfigs[0].status | object | not set | Optional raw resource status rendered as-is. |
| vmServiceScrapes | list | [] | VMServiceScrape resources to render. |
| vmServiceScrapes[0].annotations | object | {} | Resource-specific annotations merged with chart annotations. |
| vmServiceScrapes[0].apiVersion | string | .Values.apiVersions.vmServiceScrape | Optional apiVersion override for this resource. |
| vmServiceScrapes[0].labels | object | {} | Resource-specific labels merged with chart labels. |
| vmServiceScrapes[0].name | string | required | Resource name. |
| vmServiceScrapes[0].namespace | string | .Release.Namespace | Namespace for the resource. Defaults to the release namespace. |
| vmServiceScrapes[0].spec | object | {} | Raw VMServiceScrape spec rendered as-is. |
| vmServiceScrapes[0].status | object | not set | Optional raw resource status rendered as-is. |
| vmStaticScrapes | list | [] | VMStaticScrape resources to render. |
| vmStaticScrapes[0].annotations | object | {} | Resource-specific annotations merged with chart annotations. |
| vmStaticScrapes[0].apiVersion | string | .Values.apiVersions.vmStaticScrape | Optional apiVersion override for this resource. |
| vmStaticScrapes[0].labels | object | {} | Resource-specific labels merged with chart labels. |
| vmStaticScrapes[0].name | string | required | Resource name. |
| vmStaticScrapes[0].namespace | string | .Release.Namespace | Namespace for the resource. Defaults to the release namespace. |
| vmStaticScrapes[0].spec | object | {} | Raw VMStaticScrape spec rendered as-is. |
| vmStaticScrapes[0].status | object | not set | Optional raw resource status rendered as-is. |

## Included Values Files

- [values.yaml](values.yaml): minimal defaults that render no resources.
- [values.docs.yaml](values.docs.yaml): expanded `helm-docs` source that exposes nested value fields in the generated README.
- [values.yaml.example](values.yaml.example): complete example covering every supported resource type.

Use [values.yaml.example](values.yaml.example) as a starting point and remove the sections you do not need.

## Testing

The repository uses three test layers:

- `tests/units/` for `helm-unittest` suites and backward compatibility checks
- `tests/e2e/` for local kind-based Helm install checks against vendored VictoriaMetrics Operator CRDs
- `tests/smokes/` for render and schema smoke scenarios

Representative local commands:

```bash
helm lint . -f values.yaml.example
helm template nuc-victoria-metrics . -f values.yaml.example
helm unittest -f 'tests/units/*_test.yaml' .
sh tests/units/backward_compatibility_test.sh
python3 tests/smokes/run/smoke.py --scenario example-render
make test-e2e
```

Detailed test documentation is available in [docs/TESTS.MD](docs/TESTS.MD).

Local setup instructions for the development and test toolchain are available in [docs/DEPENDENCY.md](docs/DEPENDENCY.md).

The `e2e` layer is intentionally kept out of GitLab CI and is expected to be run locally through [Makefile](Makefile) or directly via `tests/e2e/test-e2e.sh`.

## Notes

- Keep the chart API versions aligned with the VictoriaMetrics CRD versions served by your cluster.
- `tests/e2e/crds/victoriametrics-operator-crds.yaml` vendors the six CRDs exercised by this chart from the upstream operator bundle.
- `tests/schemas/` contains vendored JSON schemas derived from the same CRD source for deterministic `kubeconform` validation.
- Prefer managing `spec` through Helm and let the operator own `status`.

## Repository Layout

| Path | Purpose |
|------|---------|
| [Chart.yaml](Chart.yaml) | Chart metadata. |
| [values.yaml](values.yaml) | Minimal runtime defaults that render no resources. |
| [values.docs.yaml](values.docs.yaml) | Expanded `helm-docs` source for the generated values table. |
| [docs/README.md.gotmpl](docs/README.md.gotmpl) | Template used by `helm-docs` to build `README.md`. |
| [.pre-commit-config.yaml](.pre-commit-config.yaml) | Local hooks, including automatic `helm-docs` generation on commit. |
| [values.yaml.example](values.yaml.example) | Full example configuration. |
| [values.schema.json](values.schema.json) | JSON schema for chart values. |
| [templates/](templates) | One template per supported VictoriaMetrics Operator kind plus shared helpers. |
| [tests/units/](tests/units) | Compact Helm unit suites and backward compatibility checks. |
| [tests/e2e/](tests/e2e) | kind-based end-to-end installation checks. |
| [tests/schemas/](tests/schemas) | Vendored CRD JSON schemas used by `kubeconform`. |
| [tests/smokes/](tests/smokes) | Smoke scenarios for render and schema validation. |
| [docs/DEPENDENCY.md](docs/DEPENDENCY.md) | Local dependency installation guide for development and tests. |
| [docs/TESTS.MD](docs/TESTS.MD) | Detailed testing documentation. |
