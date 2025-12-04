import cProfile
import re
import random
import string

# --------------------------
# Slow Version
# --------------------------
def clean_text_slow(text):
    return ''.join(c.lower() for c in text if c.isalnum() or c.isspace())

def batch_process_slow(texts):
    results = []
    for t in texts:
        t_clean = clean_text_slow(t)
        t_transformed = t_clean[::-1]
        results.append(t_transformed)
    return results

# --------------------------
# Optimized Version
# --------------------------
def clean_text_fast(text):
    cleaned = re.sub(r'[^A-Za-z0-9\s]+', '', text)
    return cleaned.lower()

def batch_process_fast(texts):
    results = []
    for t in texts:
        t_clean = clean_text_fast(t)
        t_transformed = t_clean[::-1]
        results.append(t_transformed)
    return results

# --------------------------
# Generate Large Input
# --------------------------
texts = [
    ''.join(random.choices(string.ascii_letters + string.punctuation, k=200))
    for _ in range(5000)
]

# --------------------------
# Profile Slow Version
# --------------------------
print("\n--- Profiling SLOW Version ---")
profiler = cProfile.Profile()
profiler.enable()
batch_process_slow(texts)
profiler.disable()
profiler.print_stats(sort="cumulative")

# --------------------------
# Profile Optimized Version
# --------------------------
print("\n--- Profiling OPTIMIZED Version ---")
profiler = cProfile.Profile()
profiler.enable()
batch_process_fast(texts)
profiler.disable()
profiler.print_stats(sort="cumulative")
