install:
	pip3 install -r requirements.txt

test:
	python3 -m unittest

scan:
	bandit -q sites.py

audit:
	pip-audit --no-deps --disable-pip -r requirements.txt

.PHONY: install test scan audit
