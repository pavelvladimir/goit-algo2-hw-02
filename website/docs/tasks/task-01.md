# Task 1

Task 1 optimizes a university laboratory's 3D-printer queue.

1. Validate assignment dictionaries through `PrintJob` and
   `PrinterConstraints` dataclasses.
2. Stably sort models by ascending priority number.
3. Greedily fill consecutive simultaneous-print batches without exceeding the
   maximum volume or model count.
4. Add the maximum model duration from each batch to the total time.

Sorting dominates the runtime at `O(n log n)`; the batching pass is `O(n)`.
