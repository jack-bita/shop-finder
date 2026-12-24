# Makefile: one short command per job, the same for Jack and CI. Run `make` alone to list them.
# It starts small on purpose: each card adds its own part, so a listed command always works.
# Recipe lines start with a real tab.

.PHONY: help check check-tools hooks
.DEFAULT_GOAL := help

help: ## list the commands
	@grep -E '^[a-z0-9-]+:.*## ' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*## "} {printf "  make %-15s %s\n", $$1, $$2}'

# Exactly what CI runs. FND-2 adds check-backend here and FND-3 adds check-frontend.
check: check-tools ## run everything CI runs; it must pass before any PR

check-tools: ## only the guard, the message checks, the plan and the docs
	python3 -m unittest discover -s .claude/hooks
	python3 -m unittest discover -s scripts
	python3 scripts/check_docs.py

# chmod: unzipping on Windows can drop the "may run" mark, and git then skips a hook with only a warning.
# commit.cleanup=strip: git drops `#` lines from every message, so it stores what the check read.
hooks: ## check each commit message (once per clone)
	chmod +x .githooks/commit-msg
	git config core.hooksPath .githooks
	git config commit.cleanup strip
	@echo "Done: every commit in this clone now needs a type and a Why: line."
