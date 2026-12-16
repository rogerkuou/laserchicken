from __future__ import annotations

import json
from importlib import resources
from typing import Any

from laserchicken.mcp.generator import generate_example_workflow_script
from laserchicken.mcp.schemas import ExampleWorkflowRequest


def get_example_workflow_questions() -> dict[str, Any]:
    """Return human-readable questions for collecting workflow inputs from the user.
    """
    questions_path = resources.files("laserchicken.mcp").joinpath("questions.json")
    return json.loads(questions_path.read_text(encoding="utf-8"))


def generate_example_workflow(payload: ExampleWorkflowRequest) -> dict[str, str]:
    """Generate a laserchicken Python workflow script.

    The workflow loads a point cloud, normalizes heights, crops it with a polygon,
    splits it at a height threshold, extracts neighborhood features and saves the result.
    Ask the user for required values that are not known yet instead of guessing them.
    """
    script = generate_example_workflow_script(payload)
    return {"script": script}
