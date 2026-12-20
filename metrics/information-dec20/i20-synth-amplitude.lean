import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.Linarith

namespace CanonicalTail

/-- Mixed two-coordinate difference of the absolute sign sum.
The remaining number of spins is odd. -/
theorem hinge (s : ℤ) (odd : ∃ n : ℤ, s = 2 * n + 1) :
    |s + 2| - 2 * |s| + |s - 2| = if |s| = 1 then 2 else 0 := by
  obtain ⟨n, hn⟩ := odd
  simp only [abs_eq_max_neg]
  split <;> omega

/-- Squared norms after contracting successive complete blocks. -/
theorem contract (x : ℕ → ℝ) (T : ℕ) (w : ℝ) (hw : w ≤ 1)
    (h0 : x 0 ≤ 1) (step : ∀ j < T, x (j + 1) ≤ (1 - w) * x j) :
    x T ≤ (1 - w) ^ T := by
  induction T with
  | zero => simpa using h0
  | succ t ih =>
    rw [pow_succ']
    exact (step t (Nat.lt_succ_self t)).trans
      (mul_le_mul_of_nonneg_left (ih (fun j hj => step j (Nat.lt_succ_of_lt hj)))
        (sub_nonneg.mpr hw))

/-- An affinity floor and the rounding error after thinning yield the
necessary budget on the original cuts. -/
theorem budget (S k e a : ℝ) (hs : 0 ≤ S) (hk : 0 < k)
    (h : 1 - e ≤ a + Real.sqrt (S / k)) :
    k * max 0 (1 - e - a) ^ 2 ≤ S := by
  have lo : max 0 (1 - e - a) ≤ Real.sqrt (S / k) :=
    max_le (Real.sqrt_nonneg _) (by linarith)
  have bound := pow_le_pow_left₀ (le_max_left _ _) lo 2
  rw [Real.sq_sqrt (div_nonneg hs hk.le)] at bound
  rw [mul_comm]
  exact (le_div_iff₀ hk).mp bound

#print axioms hinge
#print axioms contract
#print axioms budget

end CanonicalTail
