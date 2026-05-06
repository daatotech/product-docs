# Infrastructure Navigation

Infrastructure source: `infrastructure`

## Runtime Shape

Infrastructure is managed with Terraform and wrapped by an Nx project.

`infrastructure/project.json` defines:

- `nx run infrastructure:up --subscription=<stack>`: Terraform init/apply in `infrastructure/stacks`.
- `nx run infrastructure:down --subscription=<stack>`: Terraform destroy in `infrastructure/stacks`.

Use caution before running these commands. They can change real infrastructure.

## Stacks

Environment stacks:

- `infrastructure/stacks/common`: shared Azure resources such as container registry and resource group.
- `infrastructure/stacks/development`: development stack.
- `infrastructure/stacks/demo`: demo stack.
- `infrastructure/stacks/staging/core`: staging Core stack.
- `infrastructure/stacks/production/core`: production Core stack.
- `infrastructure/stacks/daato-keycloak`: Keycloak stack.

Files to inspect first in a stack:

- `main.tf`
- `locals.tf`
- `variables.tf`
- `provider.tf` or `providers.tf`
- `backend.tf` where present.

## Reusable Modules

App/runtime modules:

- `infrastructure/modules/daato/api`: API deployment resources.
- `infrastructure/modules/daato/core`: Core deployment resources.
- `infrastructure/modules/daato-instance`: instance-level permissions/config.

Cluster and platform modules:

- `infrastructure/modules/aks-cluster`: AKS cluster.
- `infrastructure/modules/kubernetes`: Kubernetes resources such as ingress, secrets, external DNS, telepresence, config syncer.
- `infrastructure/modules/synced-secret`: synced secret plumbing.

Identity modules:

- `infrastructure/modules/keycloak/realm`
- `infrastructure/modules/keycloak/client`
- `infrastructure/modules/keycloak/user`

## What To Check During Feature Analysis

For most product features, infrastructure is secondary. Check it when documenting:

- environment-specific module availability.
- API/Core environment variables.
- Keycloak realms, clients, users, and permissions.
- ingress, external URLs, and API/frontend routing.
- secrets or external services used by a feature.
- whether a service is internal to this repo or external.

The user noted that some external services may live in separate repos and may not be present here, such as mailing. Treat missing implementation as an integration boundary rather than assuming behaviour from this repo alone.
