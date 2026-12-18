.PHONY: test demo grafico serve assets check clean
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1758 demo
grafico:
	./bin/ara1758 grafico assets/grafico.svg
serve:
	./bin/ara1758 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1758 grafico /tmp/ara1758-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1758-grafico-check.svg
	./bin/ara1758 demo > /dev/null
	./bin/ara1758 log exemplo/training.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
