import json


PRIORITY_WEIGHTS = {

    "Critical": 50,

    "High": 30,

    "Medium": 15,

    "Low": 5
}


def calculate_risk_score():

    with open(
        "data/project_data.json",
        "r"
    ) as file:

        project = json.load(file)

    modules = project.get(
        "modules",
        []
    )

    highest_risk_module = None

    highest_score = 0

    for module in modules:

        blocked_tasks = module.get(
            "blocked_tasks",
            0
        )

        priority = module.get(
            "priority",
            "Low"
        )

        priority_weight = (
            PRIORITY_WEIGHTS.get(
                priority,
                5
            )
        )

        risk_score = (

            blocked_tasks * 5

            +

            priority_weight
        )

        if risk_score > highest_score:

            highest_score = risk_score

            highest_risk_module = {

                "module":
                    module["name"],

                "score":
                    risk_score,

                "priority":
                    priority,

                "blocked_tasks":
                    blocked_tasks,

                "owner_team":
                    module.get(
                        "owner_team",
                        "Unknown"
                    )
            }

    if highest_score >= 90:

        risk_level = "Critical"

    elif highest_score >= 70:

        risk_level = "High"

    elif highest_score >= 40:

        risk_level = "Medium"

    else:

        risk_level = "Low"

    completion_percentage = round(

        (
            project["completed_tasks"]
            /
            project["total_tasks"]
        ) * 100,

        2
    )

    return {

        "project_status":
            project["project_status"],

        "completion_percentage":
            completion_percentage,

        "risk_score":
            highest_score,

        "risk_level":
            risk_level,

        "highest_risk_module":
            highest_risk_module
    }