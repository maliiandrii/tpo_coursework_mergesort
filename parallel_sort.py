import time
import multiprocessing as mp
from plant_model import Plant
from data_utils import generate_plants, verify_correctness
from sequential_sort import merge, merge_sort


def _worker_sort(chunk: list[Plant]) -> list[Plant]:
   return merge_sort(chunk)



def split_into_chunks(data: list[Plant], num_chunks: int) -> list[list[Plant]]:
   n = len(data)
   size = max(1, n // num_chunks)
   chunks = []
   for i in range(0, n, size):
       chunks.append(data[i: i + size])
   while len(chunks) > num_chunks:
       chunks[-2].extend(chunks[-1])
       chunks.pop()
   return chunks


def reduce_merge(sorted_chunks: list[list[Plant]]) -> list[Plant]:
   while len(sorted_chunks) > 1:
       next_level = []
       for i in range(0, len(sorted_chunks), 2):
           if i + 1 < len(sorted_chunks):
               next_level.append(merge(sorted_chunks[i], sorted_chunks[i + 1]))
           else:
               next_level.append(sorted_chunks[i])
       sorted_chunks = next_level
   return sorted_chunks[0]


def parallel_merge_sort(data: list[Plant], num_workers: int) -> list[Plant]:
   if len(data) <= 1 or num_workers <= 1:
       return merge_sort(data)


   chunks = split_into_chunks(data, num_workers)


   with mp.Pool(processes=num_workers) as pool:
       sorted_chunks = pool.map(_worker_sort, chunks)


   return reduce_merge(sorted_chunks)


def run_benchmark(sizes: list[int], worker_counts: list[int], seed: int = 42, runs: int = 20) -> None:
   from sequential_sort import run_benchmark as seq_benchmark


   print("=" * 65)
   print(f"Sequential baseline  ({runs} runs each)")
   print("=" * 65)
   seq_times = seq_benchmark(sizes, seed=seed, runs=runs)


   for num_workers in worker_counts:
       print(f"\n{'=' * 65}")
       print(f"Parallel  workers={num_workers}  ({runs} runs each)")
       print(f"{'=' * 65}")
       print(f"\n{'n':>12}  {'avg time (s)':>13}  {'speedup':>9}  {'correct':>8}")
       print("-" * 52)
       for n in sizes:
           data = generate_plants(n, seed=seed)
           times = []
           for _ in range(runs):
               start = time.perf_counter()
               sorted_data = parallel_merge_sort(data, num_workers=num_workers)
               times.append(time.perf_counter() - start)
           ok = verify_correctness(data, sorted_data)
           avg = sum(times) / len(times)
           speedup = seq_times[n] / avg if avg > 0 else float("inf")
           marker = " <--" if speedup >= 1.2 else ""
           print(
               f"{n:>12,}  {avg:>13.4f}  {speedup:>9.3f}x"
               f"  {'OK' if ok else 'FAIL':>8}{marker}"
           )


if __name__ == "__main__":
   print("=" * 55)
   print("Parallel Merge Sort – correctness demo")
   print("=" * 55)


   sample = generate_plants(12, seed=1)
   print("\nOriginal:")
   for p in sample:
       print(" ", p)


   result = parallel_merge_sort(sample, num_workers=4)
   print("\nSorted (4 workers):")
   for p in result:
       print(" ", p)


   print(f"\nCorrect: {verify_correctness(sample, result)}")


   cpu_count = mp.cpu_count()
   print(f"\nDetected CPUs: {cpu_count}")

   sizes = [100_000, 250_000, 500_000, 1_000_000]
   run_benchmark(sizes, worker_counts=[2, 4, 8, 10, 12, 16])
