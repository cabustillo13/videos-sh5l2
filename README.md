# Advanced Adaptation & Serving Architectures Demos

The purpose of this repository is to illustrate **practical workflows for model adaptation, performance profiling, and I/O-bound concurrency in Python**, focused on production-oriented AI engineering tasks.

---

## Demos

* **Video 1: LoRA / PEFT Fine-Tuning**
  
  **Objective:** Fine-tune a small Transformer model using LoRA adapters and observe parameter efficiency, training speed, and evaluation performance.

* **Video 2: Python Profiling with cProfile**
  
  **Objective:** Identify performance bottlenecks in a Python data pipeline using cProfile and compare a slow vs optimized implementation.

* **Video 3: Asyncio for I/O-Bound Concurrency**
  
  **Objective:** Demonstrate the performance gains of asynchronous execution for I/O-bound tasks using `asyncio.gather` versus sequential execution.

---

## Setup

1. **Open a terminal** in this repository.

2. **Create and activate a virtual environment**:

   **Using venv (Linux/macOS/Windows PowerShell):**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate    # Unix/macOS
   .\.venv\Scripts\activate     # Windows PowerShell
    ````

    **Or using conda:**

    ```bash
    conda create -n m5l2 python=3.10
    conda activate m5l2
    ```

3. **Install dependencies**:

   ```bash
   pip install -r requirements.txt
   ```

---

## Running the Demos

### Video 1: LoRA / PEFT Fine-Tuning

```bash
python lora_peft_finetune.py
```

* Loads the SST-2 dataset from GLUE.
* Injects LoRA adapters into a DistilBERT model.
* Trains only the LoRA parameters.
* Prints trainable vs total parameters.
* Evaluates accuracy on the validation set.

---

### Video 2: Profiling with cProfile

```bash
python cprofile_pipeline.py
```

* Generates a large synthetic text dataset.
* Profiles a **slow** text-processing pipeline.
* Profiles an **optimized** version of the same pipeline.
* Prints cumulative execution time for function-level comparison.

---

### Video 3: Async I/O Concurrency with asyncio

```bash
python asyncio_concurrency.py
```

* Runs a simulated remote API workload sequentially.
* Runs the same workload concurrently using `asyncio`.
* Compares total execution times.
* Demonstrates exception-safe concurrent execution.

---

## Troubleshooting

* **ModuleNotFoundError** → Ensure all dependencies are installed inside the activated virtual environment.
* **CUDA / GPU errors in Video 1** → Run on CPU or ensure your PyTorch installation matches your GPU.
