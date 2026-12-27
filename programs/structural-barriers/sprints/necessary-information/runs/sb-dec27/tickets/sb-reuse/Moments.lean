import Mathlib.Algebra.BigOperators.Field
import Mathlib.Analysis.Convex.Jensen
import Mathlib.Analysis.Convex.Mul
import Mathlib.Analysis.SpecialFunctions.Log.Deriv
import Mathlib.Tactic.Ring

/-! The weighted log-loss inequality in the converse.
    Compare the log series term by term using finite Jensen for powers. -/

namespace TwoLateRows
open Finset Real

theorem log_moment {I : Type*} [Fintype I] (z : I → ℝ) (a : ℝ)
    (ha : 0 < a) (ha' : a < 1)
    (hz : ∀ i, 0 ≤ z i) (hz' : ∀ i, z i < 1)
    (hs : 0 < ∑ i, z i)
    (budget : a * (∑ i, -Real.log (1 - z i)) ≤ (∑ i, z i) * -Real.log (1 - a)) :
    (∑ i, z i ^ 2) ≤ a * ∑ i, z i := by
  by_contra! bad
  let S := ∑ i, z i
  let p (i : I) := z i / S
  have pp (i : I) (_ : i ∈ univ) : 0 ≤ p i := div_nonneg (hz i) hs.le
  have norm : ∑ i, p i = 1 := by
    simp only [p, ← sum_div]
    exact div_self hs.ne'
  have mean : a < ∑ i, p i * z i := by
    simp only [p, div_mul_eq_mul_div, ← sum_div, ← pow_two]
    exact (lt_div_iff₀ hs).mpr bad
  have powers (n : ℕ) : S * a^n ≤ ∑ i, z i ^ (n+1) := by
    have j := (convexOn_pow (𝕜 := ℝ) n).map_sum_le pp norm
      (p := z) (fun i _ => hz i)
    simp only [smul_eq_mul] at j
    have cmp := (pow_le_pow_left₀ ha.le mean.le n).trans j
    simp only [p, div_mul_eq_mul_div, ← sum_div, ← pow_succ'] at cmp
    rw [mul_comm]
    exact (le_div_iff₀ hs).mp cmp
  have lhs := (Real.hasSum_pow_div_log_of_abs_lt_one
    (show |a| < 1 by rwa [abs_of_pos ha])).mul_left S
  have rhs : HasSum (fun n : ℕ => ∑ i, z i ^ (n+1) / ((n : ℝ)+1))
      (∑ i, -Real.log (1 - z i)) :=
    hasSum_sum (f := fun i (n : ℕ) => z i ^ (n+1) / ((n : ℝ)+1))
      fun i _ => Real.hasSum_pow_div_log_of_abs_lt_one (by rw [abs_of_nonneg (hz i)]; exact hz' i)
  apply (not_lt_of_ge budget)
  refine hasSum_lt (i := 1) ?_ ?_ lhs (rhs.mul_left a)
  · intro n
    simp only [← sum_div, ← mul_div_assoc]
    apply div_le_div_of_nonneg_right _ (by positivity)
    calc
      _ = a * (S * a^n) := by rw [pow_succ]; ring
      _ ≤ _ := mul_le_mul_of_nonneg_left (powers n) ha.le
  · simp only [← sum_div, ← mul_div_assoc]
    apply div_lt_div_of_pos_right _ (by positivity)
    calc
      _ = a * (a * S) := by ring
      _ < _ := mul_lt_mul_of_pos_left bad ha

#print axioms log_moment
end TwoLateRows
