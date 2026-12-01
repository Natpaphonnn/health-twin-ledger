# health-twin-ledger — one-command targets.
#   make setup   create .venv with pinned dependencies (Python >= 3.10; 3.12 preferred)
#   make data    download Synthea sample + NHANES subset, build person records (git-ignored)
#   make demo    offline demo (<10 min): sample persons + cached responses, no API key needed
#   make eval    full evaluation (uses cache; calls the model only for missing responses, within budget)
#   make test    unit tests
PYTHON ?= $(shell command -v python3.12 || command -v python3.11 || command -v python3.10 || command -v python3)
VENV := .venv
PY := $(VENV)/bin/python

.PHONY: setup setup-local data demo eval test pilot check clean-cache

setup:
	$(PYTHON) -m venv $(VENV)
	$(PY) -m pip install -q --upgrade pip
	$(PY) -m pip install -q -r requirements.txt
	$(PY) -m pip install -q --no-deps -e .
	@$(PY) -c "import sys; print('python', sys.version.split()[0], 'OK')"

setup-local: setup   ## optional: Apple-silicon local model backend (mlx)
	$(PY) -m pip install -q -r requirements-local.txt

data:
	$(PY) scripts/fetch_synthea.py
	$(PY) scripts/fetch_nhanes.py

demo:
	$(PY) -m htl.cli demo

eval:
	$(PY) -m htl.cli eval --source synthea --split eval
	$(PY) -m htl.cli eval --source nhanes --split eval
	$(PY) -m htl.cli eval --source synthea --split replication --model claude-sonnet-5-5 --tag synthea_replication_sonnet
	$(PY) -m htl.cli report
	$(PY) -m htl.cli readme

pilot:   ## rule development on the dev split (never reported as results)
	$(PY) -m htl.cli eval --source synthea --split dev --tag pilot

test:
	$(PY) -m pytest -q

check:
	bash scripts/prepush_check.sh
