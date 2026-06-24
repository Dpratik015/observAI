
# NO NEED AFTER MCP


from tools.kubernetes_tool import get_resource
from rag.rag_service import search

TOOLS = {

    "get_resource": {

        "description": "Retrieve Kubernetes resources",

        "function": get_resource,

        "parameters": [

            "resource_type",

            "namespace"

        ]

    },

    "search_rag": {

        "description": "Search internal runbooks",

        "function": search,

        "parameters": [

            "query"

        ]

    }

}
