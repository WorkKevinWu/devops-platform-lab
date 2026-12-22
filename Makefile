.PHONY: test lint audit build image-scan run

IMAGE ?= devops-platform-api
PYTHON ?= python

test:
	$(PYTHON) -m pytest -q app/tests

lint:
	$(PYTHON) -m ruff check app

audit:
	$(PYTHON) -m pip_audit -r app/requirements-dev.txt

build:
	docker build -f app/Dockerfile -t $(IMAGE) app

image-scan:
	trivy image --exit-code 1 --ignorefile .trivyignore.yaml --severity HIGH,CRITICAL $(IMAGE)
run:
	docker run --rm -p 8000:8000 $(IMAGE)
	
TF_ROOTS := infra/terraform/environments/dev infra/terraform/environments/prod

.PHONY: terraform-fmt terraform-validate terraform-lint terraform-security terraform-check

terraform-fmt:
	terraform fmt -check -recursive infra/terraform

terraform-validate:
	@set -eu; \
	for dir in $(TF_ROOTS); do \
		terraform -chdir="$$dir" init -backend=false -lockfile=readonly; \
		terraform -chdir="$$dir" validate; \
	done

terraform-lint:
	@set -eu; \
	for dir in $(TF_ROOTS); do \
		tflint --chdir="$$dir"; \
	done

terraform-security:
	@set -eu; \
	for dir in $(TF_ROOTS); do \
		checkov -d "$$dir" --framework terraform; \
	done

terraform-check: terraform-fmt terraform-validate terraform-lint terraform-security
