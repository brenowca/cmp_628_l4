TEX := latexmk
TEXFLAGS := -pdf

.PHONY: report clean

report:
	$(TEX) $(TEXFLAGS) main.tex

clean:
	rm -f *.aux *.log *.out *.toc *.fls *.fdb_latexmk

