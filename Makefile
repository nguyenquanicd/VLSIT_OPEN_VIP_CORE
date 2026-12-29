PYTHON ?= python
RUN = $(PYTHON) -B common_env/run.py

.PHONY: help list bootstrap checkout check test
help:
	@echo "make list       Show planned VIPs and pinned revisions"
	@echo "make bootstrap  Create empty local VIP layouts"
	@echo "make checkout   Initialize pinned submodules"
	@echo "make check      Check flow pin, catalog and module layout"
	@echo "make test       Run repository tests"
list bootstrap checkout check:
	$(RUN) $@
test:
	$(PYTHON) -B scripts/test_repository.py
