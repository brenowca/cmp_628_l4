import csv
import os
import re
import sys


def parse_block(lines):
    instance = None
    k = None
    impl = None
    expanded = None
    search_time = None
    total_time = None
    for line in lines:
        line = line.strip()
        m = re.match(r"Instance\s+(\d+)\s+with\s+k=(\d+)", line)
        if m:
            instance = int(m.group(1))
            k = int(m.group(2))
        if "Built-in implementation" in line:
            impl = "builtin_pdb"
        elif "PlanOpt implementation" in line:
            impl = "planopt_pdb"
        m = re.search(r"Expanded until last jump:\s+(\d+)", line)
        if m:
            expanded = int(m.group(1))
        m = re.search(r"Search time:\s+([0-9.]+)", line)
        if m:
            search_time = float(m.group(1))
        m = re.search(r"Total time:\s+([0-9.]+)", line)
        if m:
            total_time = float(m.group(1))
    if None in (instance, k, impl, expanded, search_time, total_time):
        return None
    return {
        "instance": instance,
        "k": k,
        "impl": impl,
        "expanded": expanded,
        "search_time": search_time,
        "total_time": total_time,
    }


def parse_log(path):
    results = []
    with open(path, "r", encoding="utf-8") as f:
        block = []
        for line in f:
            if line.strip() == "" and block:
                rec = parse_block(block)
                if rec:
                    results.append(rec)
                block = []
            else:
                block.append(line)
        if block:
            rec = parse_block(block)
            if rec:
                results.append(rec)
    return results


def main():
    results_dir = os.path.join("results", "ex2c")
    log_path = os.path.join(results_dir, "raw.log")
    if not os.path.exists(log_path):
        print(f"Log file not found: {log_path}", file=sys.stderr)
        sys.exit(1)
    records = parse_log(log_path)
    csv_path = os.path.join(results_dir, "results.csv")
    fieldnames = ["instance", "k", "impl", "expanded", "search_time", "total_time"]
    with open(csv_path, "w", newline="", encoding="utf-8") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        for rec in sorted(records, key=lambda r: (r["k"], r["instance"], r["impl"])):
            writer.writerow(rec)

    tables_dir = os.path.join("report", "tables")
    os.makedirs(tables_dir, exist_ok=True)
    tex_path = os.path.join(tables_dir, "ex2c_results.tex")
    with open(tex_path, "w", encoding="utf-8") as tex:
        tex.write("\\begin{tabular}{llllll}\n")
        tex.write("\\toprule\n")
        tex.write("Instance & $k$ & Impl & Expanded & Search time & Total time\\\\\n")
        tex.write("\\midrule\n")
        for rec in sorted(records, key=lambda r: (r["k"], r["instance"], r["impl"])):
            impl=rec['impl'].replace('_', '\\_')
            line = (
                f"{rec['instance']} & {rec['k']} & {impl} & "
                f"{rec['expanded']} & {rec['search_time']:.3f} & "
                f"{rec['total_time']:.3f}\\\\\n"
            )
            tex.write(line)
        tex.write("\\bottomrule\n")
        tex.write("\\end{tabular}\n")


if __name__ == "__main__":
    main()
