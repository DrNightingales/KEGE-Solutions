XELATEX = xelatex -interaction=nonstopmode -halt-on-error
SOURCES := $(wildcard [0-9][0-9]/solution.tex [0-9][0-9]/*.py [0-9][0-9]/*.png)

DOCUMENTS := book $(basename $(wildcard [0-9][0-9]/solution.tex))
AUX_EXTENSIONS := aux log out toc fls fdb_latexmk synctex synctex.gz xdv

.PHONY: all tidy clean
all: book.pdf

book.pdf: book.tex $(SOURCES) Makefile
	$(XELATEX) book.tex
	$(XELATEX) book.tex

.SECONDEXPANSION:
%/solution.pdf: %/solution.tex book.tex Makefile $$(wildcard $$*/*.py $$*/*.png)
	cd $* && $(XELATEX) solution.tex
	cd $* && $(XELATEX) solution.tex

tidy:
	$(RM) $(foreach ext,$(AUX_EXTENSIONS),$(addsuffix .$(ext),$(DOCUMENTS)))

clean: tidy
	$(RM) $(addsuffix .pdf,$(DOCUMENTS))
