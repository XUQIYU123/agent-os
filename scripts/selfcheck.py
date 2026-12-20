#!/usr/bin/env python3
import pathlib, sys
root = pathlib.Path(__file__).resolve().parent.parent
need = ["README.md","CAPABILITY.md","RULES.md","RISK.md","AUDIT.md",
 "templates/PROJECT_STATE.md","templates/TASK_DAG.md","templates/DECISIONS.md",
 "templates/REQUIREMENTS.md","templates/ARCHITECTURE.md","templates/TEST_RESULTS.md",
 "templates/ACCEPTANCE.md","projects/README.md"]
missing=[n for n in need if not (root/n).is_file() or (root/n).stat().st_size==0]
print("OK" if not missing else f"MISSING {missing}")
sys.exit(1 if missing else 0)
