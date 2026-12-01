import csv

def simulate_isa(benchmark_name, total_ops, live_vars, branch_ratio, mem_ratio, reg_count, encoding_mode):
    spill_vars = max(0, live_vars - reg_count)
    spill_instructions = int(total_ops * 0.15 * spill_vars) if spill_vars > 0 else 0
    executed_instructions = total_ops + spill_instructions

    base_mem_ops = int(total_ops * mem_ratio)
    total_mem_ops = base_mem_ops + spill_instructions

    if encoding_mode == "Fixed-32":
        code_size_bytes = executed_instructions * 4
    elif encoding_mode == "Fixed-16":
        overhead_inst = int(executed_instructions * 0.12)
        executed_instructions += overhead_inst
        code_size_bytes = executed_instructions * 2
    elif encoding_mode == "Variable-16/32":
        short_inst = int(executed_instructions * 0.65)
        long_inst = executed_instructions - short_inst
        code_size_bytes = (short_inst * 2) + (long_inst * 4)

    decode_penalty = int(executed_instructions * 0.10) if encoding_mode == "Variable-16/32" else 0
    total_cycles = executed_instructions + (total_mem_ops * 3) + decode_penalty

    return {
        "Benchmark": benchmark_name,
        "Registers": reg_count,
        "Encoding": encoding_mode,
        "Executed_Instructions": executed_instructions,
        "Memory_Accesses": total_mem_ops,
        "Code_Size_Bytes": code_size_bytes,
        "Total_Cycles": total_cycles
    }

benchmarks = [
    ("ALU-Intensive", 1000, 10, 0.10, 0.15),
    ("Control-Heavy", 1000, 14, 0.35, 0.20),
    ("Data-Streaming", 1000, 24, 0.15, 0.40),
]

registers = [8, 16, 32]
encodings = ["Fixed-32", "Fixed-16", "Variable-16/32"]

results = []
for b_name, ops, l_vars, b_rat, m_rat in benchmarks:
    for reg in registers:
        for enc in encodings:
            results.append(simulate_isa(b_name, ops, l_vars, b_rat, m_rat, reg, enc))

with open("results.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=results[0].keys())
    writer.writeheader()
    writer.writerows(results)

print("SUCCESS! Both simulation.py and results.csv are now on your Desktop.")
