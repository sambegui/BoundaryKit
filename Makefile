SHELL := /usr/bin/env bash

DOCS_PYTHON ?= python3
DOCS_REQUIREMENTS ?= requirements-docs.txt
PYTHON_FILES := site/build_docs.py scripts/public-safety-scan $(wildcard scripts/*.py) $(wildcard src/boundarykit/*.py) $(wildcard tests/*.py)
YAML_FILES := action.yml $(shell find .github examples -type f \( -name '*.yml' -o -name '*.yaml' \) | sort)
PUBLIC_PATHS := README.md SECURITY.md LICENSE Makefile requirements-docs.txt docs site examples platform deploy scripts tests .github action.yml pyproject.toml

.PHONY: ci syntax yaml test packet public-safety site-check docs docs-build docs-deps

ci: syntax yaml test packet public-safety

syntax:
	$(DOCS_PYTHON) -c 'import ast, pathlib, sys; [ast.parse(pathlib.Path(p).read_text(), filename=p) for p in sys.argv[1:]]; print("Python syntax: PASS")' $(PYTHON_FILES)

yaml:
	@if command -v ruby >/dev/null 2>&1; then \
		ruby -rpsych -e 'ARGV.each { |f| Psych.parse_file(f); puts "YAML ok: #{f}" }' $(YAML_FILES); \
	else \
		echo "ruby not installed; skipping YAML parse"; \
	fi

test:
	PYTHONPATH=src $(DOCS_PYTHON) -m unittest discover -s tests -v

packet:
	PYTHONPATH=src $(DOCS_PYTHON) -m boundarykit check docs/worked-example.md

public-safety: site-check
	$(DOCS_PYTHON) scripts/public-safety-scan $(PUBLIC_PATHS)

site-check: docs-build
	$(DOCS_PYTHON) scripts/check-site-links.py

docs: docs-build

docs-deps:
	$(DOCS_PYTHON) -m pip install -r $(DOCS_REQUIREMENTS)

docs-build:
	@$(DOCS_PYTHON) -c 'import markdown' >/dev/null 2>&1 || { \
		echo "Missing docs dependency. Run: $(DOCS_PYTHON) -m pip install -r $(DOCS_REQUIREMENTS)" >&2; \
		exit 1; \
	}
	$(DOCS_PYTHON) site/build_docs.py
