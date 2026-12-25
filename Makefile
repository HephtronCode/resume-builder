.PHONY: all pdfs clean fonts check

ROOT := $(shell pwd)
PYTHON := python3

all: pdfs check

pdfs:
	cd build && $(PYTHON) build_resumes.py
	cp "$(ROOT)/Babatunde_Yahaya_CV_European.pdf" "$(ROOT)/site/cv/"
	cp "$(ROOT)/Babatunde_Yahaya_Resume_Universal.pdf" "$(ROOT)/site/cv/"
	cp "$(ROOT)/Babatunde_Yahaya_Resume_North_American.pdf" "$(ROOT)/site/cv/"

check:
	@test -f "$(ROOT)/Babatunde_Yahaya_CV_European.pdf" && echo "OK: European CV"
	@test -f "$(ROOT)/Babatunde_Yahaya_Resume_Universal.pdf" && echo "OK: Universal Resume"
	@test -f "$(ROOT)/Babatunde_Yahaya_Resume_North_American.pdf" && echo "OK: North American Resume"
	@test -f "$(ROOT)/site/cv/Babatunde_Yahaya_CV_European.pdf" && echo "OK: CV copied to site/cv/"
	@test -f "$(ROOT)/site/cv/Babatunde_Yahaya_Resume_Universal.pdf" && echo "OK: Universal copied to site/cv/"
	@test -f "$(ROOT)/site/cv/Babatunde_Yahaya_Resume_North_American.pdf" && echo "OK: North American copied to site/cv/"

fonts:
	@echo "Fonts are self-hosted from site/assets/fonts/ (Inter + JetBrains Mono)"

clean:
	rm -f "$(ROOT)/Babatunde_Yahaya_CV_European.pdf"
	rm -f "$(ROOT)/Babatunde_Yahaya_Resume_Universal.pdf"
	rm -f "$(ROOT)/Babatunde_Yahaya_Resume_North_American.pdf"
	rm -f "$(ROOT)"/site/cv/*.pdf
