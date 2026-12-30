import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Lines
open Finset

/-- A scalar line vertex has one reading (t-1)d and t-1 readings -d.
For the simplex proof, the weighted absolute value at an arbitrary entry
is bounded by interpolation between -d and (t-1)d. -/
theorem simplexEntry (t d g : ℝ) (ht : 2 ≤ t) (hg : 0 ≤ g)
    (hcap : g ≤ t*d) : t*|g-d| ≤ (t*d-g)+(t-1)*g := by
  rcases le_total g d with h | h
  · rw [abs_of_nonpos (sub_nonpos.mpr h)]
    nlinarith
  · rw [abs_of_nonneg (sub_nonneg.mpr h)]
    nlinarith

/-- Interpolation summed over t coordinates. -/
theorem simplexSum (t d G S : ℝ) (ht : 2 ≤ t) (hg : G ≤ t*d)
    (he : t*S ≤ t*(t*d)+(t-2)*G) : S ≤ (2*t-2)*d := by
  apply le_of_mul_le_mul_left _ (by linarith : 0 < t)
  nlinarith only [he, mul_le_mul_of_nonneg_left hg (sub_nonneg.mpr ht)]

/-- The opposite-sum slack h and the cell slacks g_i sum to t*d.
This identity represents all corners with the same affine multipliers. -/
theorem allocation (t d h G R T : ℝ) (hs : h+G = t*d) :
    t*R-d*t*T = t*R-(h+G)*T := by
  rw [hs]
  ring

/-- Lower estimate for the radial test in terms of a sparse vector. -/
theorem concentrated {ι : Type*} (s : Finset ι) (z : ι → ℝ)
    (hz : (s.card : ℝ) ≤ ∑ i ∈ s, z i) :
    2*(s.card : ℝ) - 2*((s.filter (fun i => z i ≠ 0)).card : ℝ) ≤
      ∑ i ∈ s, |z i-1| := by
  classical
  have h : ∑ i ∈ s, (z i + 1 - 2*(if z i ≠ 0 then (1:ℝ) else 0)) ≤
      ∑ i ∈ s, |z i-1| := by
    apply sum_le_sum
    intro i _
    by_cases hi : z i = 0
    · simp [hi]
    · simp only [hi, ne_eq, not_false_eq_true, if_true]
      linarith only [le_abs_self (z i - 1)]
  simp only [sum_sub_distrib, sum_add_distrib, sum_const, nsmul_eq_mul,
    mul_one, ← mul_sum, ← sum_filter] at h
  simp at h
  linarith

/-- Two nonzero counts of prescribed-one lines require at least one
additional fixed zero on both banks. -/
theorem discount (k : ℕ) : (k:ℝ) ≤ (2:ℝ)^k / 2 := by
  induction k with
  | zero => norm_num
  | succ k ih =>
    cases k with
    | zero => norm_num
    | succ l =>
      rw [pow_succ]
      push_cast at *
      linarith [Nat.cast_nonneg (α := ℝ) l]

theorem doubleDiscount (k : ℕ) : (k:ℝ) ≤ (2:ℝ)^(k+1) / 4 := by
  rw [pow_succ]
  linarith [discount k]

#print axioms simplexEntry
#print axioms simplexSum
#print axioms allocation
#print axioms concentrated
#print axioms discount
#print axioms doubleDiscount

end Lines
