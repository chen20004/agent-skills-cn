.PHONY: validate test list

validate:
	python3 tools/validate_skills.py

test:
	python3 -m unittest discover -s tests

list:
	python3 tools/skillctl.py list
