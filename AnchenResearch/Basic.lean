module

public import Mathlib.Data.Nat.Basic

public section

namespace AnchenResearch

/-- A small example supporting lemma. Replace with your proof development. -/
theorem add_self_eq_two_mul (n : ℕ) : n + n = 2 * n :=
  (Nat.two_mul n).symm

end AnchenResearch
