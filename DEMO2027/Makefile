XELATEX = xelatex -interaction=nonstopmode -halt-on-error
SOURCES := $(wildcard [0-9][0-9]/solution.tex [0-9][0-9]/*.py [0-9][0-9]/*.png)

.PHONY: all clean
all: book.pdf

book.pdf: book.tex $(SOURCES) Makefile
	$(XELATEX) book.tex
	$(XELATEX) book.tex

.SECONDEXPANSION:
%/solution.pdf: %/solution.tex book.tex Makefile $$(wildcard $$*/*.py $$*/*.png)
	cd $* && $(XELATEX) solution.tex
	cd $* && $(XELATEX) solution.tex

clean:
	$(RM) $(foreach ext,aux log out toc,book.$(ext) [0-9][0-9]/solution.$(ext))
