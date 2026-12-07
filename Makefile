.PHONY: help docs-lint progress show-tree

help:
	@echo "Enterprise AI Cyber Defense Platform"
	@echo "  make progress   - Show PROGRESS.md"
	@echo "  make show-tree  - Show Lesson 01 related paths"
	@echo "  make docs-lint  - Check required Lesson 01 doc paths exist"

progress:
	@type PROGRESS.md

show-tree:
	@echo "Lesson 01 paths:"
	@echo "  .cursor/rules/"
	@echo "  docs/learning/ docs/architecture/ docs/threat-model/"
	@echo "  docs/deployment/ docs/operations/"
	@echo "  platform/llm-serving/ apps/ labs/01-llm-fundamentals/"
	@echo "  security/ reports/ deploy/helm/"

docs-lint:
	@powershell -NoProfile -Command "$$paths=@('.cursor/rules/00-project-context.mdc','README.md','ROADMAP.md','PROGRESS.md','CHANGELOG.md'); $$missing=@(); foreach($$p in $$paths){ if(-not (Test-Path $$p)){ $$missing+=$$p } }; if($$missing.Count -gt 0){ Write-Error ('Missing: ' + ($$missing -join ', ')); exit 1 } else { Write-Output 'docs-lint: OK' }"
