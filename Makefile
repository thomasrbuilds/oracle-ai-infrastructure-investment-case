.PHONY: all test clean

all:
	python run_analysis.py --check

test:
	python -m unittest -v test_model.py

clean:
	find . -maxdepth 1 -type f -name '*.png' -delete
	rm -f model_summary.json
