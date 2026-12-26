import Mathlib.Data.Nat.Basic

namespace ClusterThreshold

/-- The extra factor 20 in the correction estimate is absorbed once j ≥ 3.
    Multiply both sides by 2^(24*j) before using this inequality. -/
theorem estimate (j : ℕ) (hj : 3 ≤ j) :
    20 * (40 * 26)^j ≤ (2^12)^j := by
  induction j, hj using Nat.le_induction with
  | base => decide
  | succ j _ ih =>
    rw [Nat.pow_succ, Nat.pow_succ (2^12 : ℕ) j, ← Nat.mul_assoc]
    exact Nat.mul_le_mul ih (by decide)

#print axioms estimate

end ClusterThreshold
