import json

from tools.tfidf_retriever import (
    retrieve_documents_tfidf
)


def analyze_project():

    with open(
        "data/project_data.json",
        "r"
    ) as file:

        project = json.load(file)

    bottleneck = max(
        project["modules"],
        key=lambda x: x["blocked_tasks"]
    )

    completion_percentage = round(
        (
            project["completed_tasks"]
            /
            project["total_tasks"]
        ) * 100,
        2
    )

    bottleneck_name = (
        bottleneck["name"]
    )

    documentation = (
        retrieve_documents_tfidf(
            bottleneck_name
        )
    )

    return {

        "project_name":
            project["project_name"],

        "completion_percentage":
            completion_percentage,

        "blocked_tasks":
            project["blocked_tasks"],

        "bottleneck_module":
            bottleneck_name,

        "bottleneck_tasks":
            bottleneck["blocked_tasks"],

        "team_capacity":
            project["team_capacity"],

        "active_developers":
            project["active_developers"],

        "documentation_evidence":
            documentation
    }