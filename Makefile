.PHONY: build test demo grafico serve assets check clean

build:
	./bin/ara1006 --version

test:
	python3 -m unittest discover -s tests -v

demo:
	./bin/ara1006 demo

grafico:
	./bin/ara1006 grafico assets/grafico.svg

serve:
	./bin/ara1006 serve

assets:
	python3 tools/make_assets.py

check: test
	./bin/ara1006 demo
	./bin/ara1006 guide exemplo/restauracao.json
	./bin/ara1006 grafico /tmp/grafico-1006.svg
	diff assets/grafico.svg /tmp/grafico-1006.svg

clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
