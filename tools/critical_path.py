import json


def analyze_critical_path():

    with open(
        "data/project_data.json",
        "r"
    ) as file:

        project = json.load(file)

    dependencies = project.get(
        "dependencies",
        []
    )

    critical_paths = []

    for dependency in dependencies:

        path = {

            "start":
                dependency["depends_on"],

            "end":
                dependency["module"]
        }

        critical_paths.append(
            path
        )

    longest_path = []

    for dependency in dependencies:

        longest_path.append(
            dependency["depends_on"]
        )

        longest_path.append(
            dependency["module"]
        )

    unique_path = []

    for module in longest_path:

        if module not in unique_path:

            unique_path.append(
                module
            )

    return {

        "critical_path":
            unique_path,

        "dependency_count":
            len(dependencies),

        "dependencies":
            critical_paths
    }