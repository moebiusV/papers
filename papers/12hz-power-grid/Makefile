# papers/12hz-power-grid/Makefile — 12 Hz Power for Energy Security
# Pipeline: chapters/*.md + outline.txt -> buildabook -> typst -> PDF / HTML
SLUG := 12hz-power-grid
ROOT ?= $(abspath ../..)

OUTPUT := $(SLUG)
ENGINE := typst

CHAPTERS := \
	chapters/00-foreword.md \
	chapters/01-executive-summary.md \
	chapters/02-white-paper.md \
	chapters/03-ac-vs-dc-comparison.md \
	chapters/04-transformer-architecture.md \
	chapters/05-grid-transition-plan.md \
	chapters/06-field-guide-electricians.md \
	chapters/07-conclusion.md \
	chapters/08a-appendix-a-grid-cutover.md \
	chapters/08b-appendix-b-calculations.md \
	chapters/08-standards-and-references.md \
	chapters/09-appendix-c-licence.md

BOOK_TYP := book.header.typ
BOOK_HTML_TYP := book.html.typ

PDF   := $(OUTPUT).pdf
HTML  := $(OUTPUT).html
COVER := $(OUTPUT)-cover.pdf

.PHONY: build pdf html cover check readme calc clean

build: pdf html cover

check:
	@buildabook check

pdf: $(PDF)

html: $(HTML)

cover: $(COVER)

# The cover depends on the PDF: buildabook cover reads the page count and
# sets the spine width in cover.typ, so the spine follows the book.
$(COVER): cover.typ cover.png $(PDF)
	@echo "  BUILDABOOK COVER $(SLUG)"
	@buildabook cover

$(PDF): $(BOOK_TYP) $(CHAPTERS) outline.txt filemap.txt book.conf
	@echo "  BUILDABOOK $(SLUG)"
	@buildabook check
	@buildabook typst
	@buildabook pdf

$(HTML): $(BOOK_HTML_TYP) $(CHAPTERS) outline.txt filemap.txt book.conf
	@echo "  BUILDABOOK HTML $(SLUG)"
	@buildabook html

calc:
	@echo "  CALC calc/results.md + chapters/08b-appendix-b-calculations.md"
	@python3 -I calc/model.py --appendix

readme:
	@echo "  BUILDABOOK README $(SLUG)"
	@buildabook readme

clean:
	rm -f $(PDF) $(HTML) $(COVER)
