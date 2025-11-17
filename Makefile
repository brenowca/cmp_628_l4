FD_DIR := fast-downward
REPORT_DIR := report
RESULTS_DIR := results
ANALYSIS_DIR := analysis

.PHONY: all build test-projections exp-2c exp-2e experiments tables plots report clean distclean

all: report

build:
	cd $(FD_DIR) && ./build.py

test-projections: build
	cd $(FD_DIR) && ./fast-downward.py --test-projections

exp-2c:
	chmod +x run-ex-c
	./run-ex-c

exp-2e:
	chmod +x run-ex-e
	./run-ex-e

experiments: exp-2c exp-2e

tables:
	python3 $(ANALYSIS_DIR)/parse_ex2c.py
	python3 $(ANALYSIS_DIR)/parse_ex2e.py

plots: tables
	python3 $(ANALYSIS_DIR)/plot_results.py

report: plots
	$(MAKE) -C $(REPORT_DIR) report

clean:
	$(MAKE) -C $(REPORT_DIR) clean || true

distclean: clean
	rm -rf $(FD_DIR)/builds
	rm -rf $(RESULTS_DIR)

