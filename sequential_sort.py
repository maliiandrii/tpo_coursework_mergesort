import time
from plant_model import Plant
from data_utils import generate_plants, verify_correctness


def merge(left: list[Plant], right: list[Plant]) -> list[Plant]:
   result = []
   i = 0
   j = 0
   while i < len(left) and j < len(right):
       if left[i] <= right[j]:
           result.append(left[i])
           i += 1
       else:
           result.append(right[j])
           j += 1
   result.extend(left[i:])
   result.extend(right[j:])
   return result


def merge_sort(data: list[Plant]) -> list[Plant]:
   if len(data) <= 1:
       return data
   mid = len(data) // 2
   left  = merge_sort(data[:mid])
   right = merge_sort(data[mid:])
   return merge(left, right)


def run_benchmark(sizes: list[int], seed: int = 42, runs: int = 20) -> dict[int, float]:
   results: dict[int, float] = {}
   print(f"\n{'n':>12}  {'avg time (s)':>13}  {'correct':>8}")
   print("-" * 40)
   for n in sizes:
       data = generate_plants(n, seed=seed)
       times = []
       ok = True
       for _ in range(runs):
           start = time.perf_counter()
           sorted_data = merge_sort(data)
           times.append(time.perf_counter() - start)
       ok = verify_correctness(data, sorted_data)
       avg = sum(times) / len(times)
       print(f"{n:>12,}  {avg:>13.4f}  {'OK' if ok else 'FAIL':>8}")
       results[n] = avg
   return results


if __name__ == "__main__":
   print("=" * 55)
   print("Sequential Merge Sort – correctness demo")
   print("=" * 55)

   sample = generate_plants(10, seed=0)
   print("\nOriginal:")
   for p in sample:
       print(" ", p)

   sorted_sample = merge_sort(sample)
   print("\nSorted (price desc, name asc):")
   for p in sorted_sample:
       print(" ", p)

   print(f"\nCorrect: {verify_correctness(sample, sorted_sample)}")

   print("\n" + "=" * 55)
   print("Performance benchmark")
   print("=" * 55)
   run_benchmark([100_000, 250_000, 500_000, 1_000_000])
