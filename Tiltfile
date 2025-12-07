# Tiltfile
load('ext://helm_remote', 'helm_remote')

# Build the analytics-jobs tenant image
docker_build(
    'analytics-jobs',
    './tenants/analytics-jobs',
    dockerfile='./tenants/analytics-jobs/Dockerfile'
)

# Render the remote Dagster Helm chart using local values
# This pulls the chart 'dagster/dagster' and applies the local values file.
dagster_yaml = helm_remote(
    'dagster',
    repo_name='dagster',
    repo_url='https://dagster-io.github.io/helm',
    values=['platform-values.yaml'],
    namespace='default',
    version='1.12.4'
)

# Deploy the tenant separately
helm_remote(
    'dagster-user-deployments',
    repo_name='dagster',
    repo_url='https://dagster-io.github.io/helm',
    values=['tenants/analytics-jobs/values.yaml'],
    namespace='default',
    version='1.12.4'
)

# Configure the webserver resource (port forwarding)
k8s_resource('dagster-dagster-webserver', port_forwards='8080:80', labels=['dagster'])

# Map the user deployment to the build
k8s_resource('dagster-user-deployments-analytics-jobs', labels=['user-code'])
