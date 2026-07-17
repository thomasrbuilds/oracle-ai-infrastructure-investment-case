.PHONY: all test clean

all:
	python run_analysis.py --check

test:
	python -m unittest discover -s tests -v

clean:
	find charts -maxdepth 1 -type f -name '*.png' -delete
	find outputs -maxdepth 1 -type f -name '*.json' -delete
