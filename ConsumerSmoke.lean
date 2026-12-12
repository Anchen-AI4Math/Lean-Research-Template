module

import AnchenResearch

-- Test the public API without importing supporting proof modules.
example (n : ℕ) : n + n = 2 * n :=
  AnchenResearch.main_result n
