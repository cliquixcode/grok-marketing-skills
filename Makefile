.DEFAULT_GOAL := help
PYTHON ?= python3
LANG_CODE ?= pt-BR

.PHONY: help validate catalog test check install-build install-bot install-all uninstall

help: ## Show available targets
	@grep -E '^[a-z-]+:.*## ' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*## "}; {printf "  \033[1m%-15s\033[0m %s\n", $$1, $$2}'

validate: ## Validate every skill
	$(PYTHON) scripts/validate_skills.py

catalog: ## Validate and regenerate catalog.json
	$(PYTHON) scripts/validate_skills.py --catalog

test: ## Run the test suite
	$(PYTHON) -m unittest discover -s tests -v

check: ## Full CI check (validation, stale catalog, tests)
	$(PYTHON) scripts/validate_skills.py --check-catalog
	$(PYTHON) -m unittest discover -s tests

install-build: ## Install skills into Grok Build (LANG_CODE=pt-BR|en)
	./install.sh --target grok-build --lang $(LANG_CODE)

install-bot: ## Install the Grok Bot launcher (LANG_CODE=pt-BR|en)
	./install.sh --target grok-bot --lang $(LANG_CODE)

install-all: ## Install into Grok Build and Grok Bot
	./install.sh --target all --lang $(LANG_CODE)

uninstall: ## Remove skills from Grok Build and the Grok Bot launcher
	./install.sh --target all --uninstall
