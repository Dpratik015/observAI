from tools.kubernetes_tool import get_pod_count


print(get_pod_count(namespace="monitoring"))