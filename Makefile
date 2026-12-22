PYTHON ?= python3
CONFIG ?= config.txt
VENV   := .venv
VPY    := $(VENV)/bin/python

PY      = $(if $(wildcard $(VPY)),$(VPY),$(PYTHON))

.PHONY: install run debug clean fclean re lint lint-strict build

install: $(VENV)/.installed

$(VENV)/.installed:
	$(PYTHON) -m venv $(VENV)
	$(VPY) -m pip install --upgrade pip
	$(VPY) -m pip install flake8 mypy build
	touch $@

run:
	$(PY) src/a_maze_ing.py $(CONFIG)

debug:
	$(PY) -m pdb src/a_maze_ing.py $(CONFIG)

test:
	$(PYTHON) -m unittest discover

clean:
	rm -rf __pycache__ .mypy_cache .pytest_cache
	rm -f maze.txt

fclean: clean
	rm -rf $(VENV) build dist *.egg-info

re:
	$(MAKE) fclean
	$(MAKE) install
	$(MAKE) run

lint: install
	$(VPY) -m flake8 .
	$(VPY) -m mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs

lint-strict: install
	$(VPY) -m flake8 .
	$(VPY) -m mypy . --strict

build: install
	$(VPY) -m build
	cp dist/mazegen-*.whl dist/mazegen-*.tar.gz .