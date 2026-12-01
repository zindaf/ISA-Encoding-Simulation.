# ISA-Encoding-Simulation. 
# ISA Encoding Density and Register Pressure Simulation

**Author:** Zineddine Mahbous (Student ID: 70616)  
**Course:** Architecture of Computers (CII3SE003CI) — Vistula University (Winter Semester 2026/2027)

## Overview
This repository contains the Python simulation script (`simulation.py`) and raw experimental dataset (`results.csv`) for the research paper *"Evaluating Instruction Encoding Density and Register Pressure Trade-Offs in a Simulated Instruction Set Architecture."*

The simulation evaluates **27 architectural configurations** across:
- **Workloads (3):** ALU-Intensive (10 live variables), Control-Heavy (14 live variables), and Data-Streaming (24 live variables)
- **Register File Sizes (3):** 8, 16, and 32 general-purpose registers
- **Instruction Encoding Formats (3):** Fixed-32 (4 bytes), Fixed-16 (2 bytes), and Variable-16/32 (mixed 2/4 bytes)

## Repository Contents
- `simulation.py` — Deterministic Python simulator modeling register spilling, code size footprint, memory accesses, and execution cycles.
- `results.csv` — Raw experimental output across all 27 runs.
- `README.md` — Reproduction instructions and parameter documentation.

## How to Reproduce the Results
1. Ensure **Python 3.8+** is installed (uses only the Python standard library `csv` module; no external dependencies required).
2. Clone or download this repository and navigate to its directory:
   ```bash
   python3 simulation.py
   ```
3. The script will execute all 27 configurations and generate `results.csv` in the working directory.

## Limitations
- Models instruction mixes and memory latency using deterministic analytical weights rather than cycle-accurate RTL hardware synthesis or instruction-cache miss simulation.
