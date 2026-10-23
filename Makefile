.PHONY: test lint build run

IMAGE ?= devops-platform-api
PYTHON ?= python

test:
	$(PYTHON) -m pytest -q app/tests

lint:
	$(PYTHON) -m ruff check app

build:
	docker build -f app/Dockerfile -t $(IMAGE) app

run:
	docker run --rm -p 8000:8000 $(IMAGE)
