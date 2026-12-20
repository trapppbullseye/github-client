run:
	python3 github_client.py

test:
	python3 tests/test_smoke.py

lint:
	python3 -m py_compile github_client.py

.PHONY: run test lint
