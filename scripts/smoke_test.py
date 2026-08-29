"""Smoke test: verify all modules import and parse correctly."""
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import ast

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "smoke_out.txt")


def log(msg):
    with open(OUT, "a", encoding="utf-8") as f:
        f.write(msg + "\n")


def main():
    # Clear output file
    with open(OUT, "w", encoding="utf-8") as f:
        f.write("")

    MODULES = [
        "app.py",
        "views/home_dashboard.py",
        "views/dataset_overview.py",
        "views/interactive_analytics.py",
        "views/severity_prediction.py",
        "views/model_performance.py",
        "views/about_project.py",
        "views/data_management.py",
        "views/report_generation.py",
        "utils/styles.py",
        "utils/data_loader.py",
        "utils/insights.py",
        "utils/model_loader.py",
        "utils/charts.py",
    ]

    VIEWS = [
        "views.home_dashboard",
        "views.dataset_overview",
        "views.interactive_analytics",
        "views.severity_prediction",
        "views.model_performance",
        "views.about_project",
        "views.data_management",
        "views.report_generation",
    ]

    log("Checking syntax of all modules...")
    for mod in MODULES:
        try:
            with open(mod, encoding="utf-8") as f:
                ast.parse(f.read())
            log(f"  OK  {mod}")
        except Exception as exc:
            log(f"  FAIL-PARSE {mod}: {exc}")

    log("\nImporting view modules...")
    for view in VIEWS:
        try:
            __import__(view)
            log(f"  OK  {view}")
        except Exception as exc:
            log(f"  FAIL-IMPORT {view}: {exc}")

    log("\nSmoke test complete.")


if __name__ == "__main__":
    main()
