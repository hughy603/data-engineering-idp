# data-engineering-idp

An internal developer platform for reducing the cognitive load of data engineers developing ELT pipelines & analytic applications.

## Architecture

The platform provides [Dagster](https://dagster.io/), a DAG orchestration platform for building, running, and monitoring data pipelines.  Dagster tenants are deployed as gRPC APIs, which are exposed as Kubernetes services.  

## Development Workflow

### Prerequisites

1. **Docker Desktop** (with Kubernetes enabled or Kind installed separately)
2. **Tilt**: `choco install tilt`
3. **Task**: `choco install go-task`

### Local Development Loop

To start the platform, run:

```bash
tilt up
```

### Managing Tenants

We use [Task](https://taskfile.dev) to automate common operations.

**List available tenants:**

```bash
task list
```

**Build and Deploy a Tenant:**
This command builds the docker image, loads it into the local Kind cluster, and updates the `values.yaml` tag, which triggers a Tilt reload.

```bash
task build TENANT=streamlit-dashboard TAG=v0.0.1
```
