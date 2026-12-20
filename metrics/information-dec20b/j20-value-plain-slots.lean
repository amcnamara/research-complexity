import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SlotLists

/-- Pointwise bound for one slot hit with probability p against an
independently sampled partner. -/
theorem missed (p : ℝ) (n : ℕ) (hp : 0 ≤ p) (hq : p ≤ 1) :
    ((n : ℝ)+1) * p * (1-p)^n ≤ 1 := by
  have aux (k : ℕ) :
      ((k : ℝ)+1) * p * (1-p)^k + (1-p)^(k+1) ≤ 1 := by
    induction k with
    | zero => simp
    | succ k ih =>
      push_cast
      rw [pow_succ _ (k+1)]
      have h := pow_le_pow_of_le_one (sub_nonneg.mpr hq)
        (show 1-p ≤ 1 by linarith) (Nat.le_succ k)
      have h' := mul_le_mul_of_nonneg_left h
        (show 0 ≤ ((k : ℝ)+1)*p from mul_nonneg (by positivity) hp)
      rw [Nat.succ_eq_add_one] at h'
      linarith
  exact (le_add_of_nonneg_right (pow_nonneg (sub_nonneg.mpr hq) (n+1))).trans (aux n)

theorem erase (R c t : ℝ) (hr : 0 ≤ R) (ht : 6*t ≤ 1)
    (hc : c ≤ (1+6*t)*R) : (1-6*t)*c ≤ R := by
  have h := mul_le_mul_of_nonneg_left hc (sub_nonneg.mpr ht)
  nlinarith [mul_nonneg (sq_nonneg t) hr]

#print axioms missed
#print axioms erase
end SlotLists
