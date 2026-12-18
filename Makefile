.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1698 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1698 demo
grafico:
	./bin/ara1698 grafico assets/grafico.svg
serve:
	./bin/ara1698 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1698 grafico assets/.grafico-check.svg
	diff assets/grafico.svg assets/.grafico-check.svg
	rm -f assets/.grafico-check.svg
	./bin/ara1698 demo > /dev/null
	./bin/ara1698 lookup exemplo/terms.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
