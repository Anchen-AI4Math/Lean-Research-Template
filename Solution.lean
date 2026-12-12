module

public import AnchenResearch

public section

/-- Proves exactly the independently stated example in Challenge.lean. -/
theorem AnchenResearch.main_result (n : ℕ) : n + n = 2 * n :=
  AnchenResearch.add_self_eq_two_mul n
