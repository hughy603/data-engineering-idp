# Tiltfile
load('ext://helm_remote', 'helm_remote')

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

# Configure the webserver resource (port forwarding)
k8s_resource('dagster-dagster-webserver', port_forwards='8080:80', labels=['dagster'])

# Tenant Configuration
# Add new tenants here to have them automatically built and deployed
tenants = {
    'analytics-jobs': {'port': None, 'labels': ['user-code']},
    'streamlit-dashboard': {'port': 8501, 'labels': ['user-code']}
}

for name, config in tenants.items():
    # Build
    docker_build(
        name,
        './tenants/{}'.format(name),
        dockerfile='./tenants/{}/Dockerfile'.format(name)
    )

    # Deploy
    yaml_blob = helm(
        './charts/data-product',
        name=name,
        values=['./tenants/{}/values.yaml'.format(name)]
    )
    k8s_yaml(yaml_blob)

    # Configure Resource
    resource_kwargs = {'labels': config['labels']}
    if config['port']:
        resource_kwargs['port_forwards'] = '{}:{}'.format(config['port'], config['port'])
    
    k8s_resource(name, **resource_kwargs)
