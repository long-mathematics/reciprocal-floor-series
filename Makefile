.PHONY: verify paper
verify:
	@set -eu; t=$$(mktemp); trap 'rm -f "$$t"' EXIT; \
	python3 verify.py > "$$t"; \
	python3 audit.py >> "$$t"; \
	python3 check_reduction.py >> "$$t"; \
	python3 check_weights.py >> "$$t"; \
	python3 check_endpoints.py >> "$$t"; \
	diff -u verification.txt "$$t"; cat "$$t"

paper:
	latexmk -pdf -pdflatex='pdflatex -no-shell-escape %O %S' -outdir=build -interaction=nonstopmode -halt-on-error reciprocal-floor-series.tex
	mkdir -p output/pdf
	cp build/reciprocal-floor-series.pdf output/pdf/

.PHONY: comparison
comparison:
	latexmk -pdf -pdflatex='pdflatex -no-shell-escape %O %S' -outdir=build -interaction=nonstopmode -halt-on-error tan-comparison.tex
	mkdir -p output/pdf
	cp build/tan-comparison.pdf output/pdf/

.PHONY: figures check-figures
figures:
	python3 figures.py

check-figures:
	python3 figures.py --check
