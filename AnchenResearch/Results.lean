module

public import Mathlib.Data.Nat.Basic
import AnchenResearch.Basic

public section

/-- Example only: the public result, independently stated in Challenge.lean. -/
theorem AnchenResearch.main_result (n : ℕ) : n + n = 2 * n :=
  AnchenResearch.add_self_eq_two_mul n
