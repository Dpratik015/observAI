from kubernetes import client, config

# Load kubeconfig once
config.load_kube_config()

v1 = client.CoreV1Api()
apps_v1 = client.AppsV1Api()


def get_resource(resource_type, namespace=None):

    resource_type = resource_type.lower()

    # ---------------- Pods ----------------

    if resource_type == "pods":

        if namespace:
            result = v1.list_namespaced_pod(namespace=namespace)
        else:
            result = v1.list_pod_for_all_namespaces()

        return [pod.metadata.name for pod in result.items]

    # ---------------- Services ----------------

    elif resource_type == "services":

        if namespace:
            result = v1.list_namespaced_service(namespace=namespace)
        else:
            result = v1.list_service_for_all_namespaces()

        return [svc.metadata.name for svc in result.items]

    # ---------------- Namespaces ----------------

    elif resource_type == "namespaces":

        result = v1.list_namespace()

        return [ns.metadata.name for ns in result.items]

    # ---------------- Nodes ----------------

    elif resource_type == "nodes":

        result = v1.list_node()

        return [node.metadata.name for node in result.items]

    # ---------------- Deployments ----------------

    elif resource_type == "deployments":

        if namespace:
            result = apps_v1.list_namespaced_deployment(namespace=namespace)
        else:
            result = apps_v1.list_deployment_for_all_namespaces()

        return [dep.metadata.name for dep in result.items]

    else:
        return {
            "error": f"Unsupported resource type: {resource_type}"
        }