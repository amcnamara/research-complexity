import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace ManyLaws

/-- Change from the reverse converse (each mark charged at consecutive
    priors) to the refinement cost (each prior pays for consecutive marks). -/
theorem shift (F : ℕ → ℕ → ℝ) (L : ℕ) :
    (∑ i ∈ Finset.range L, (F i (i+1) - F (i+1) (i+1))) =
    (∑ i ∈ Finset.range L, (F i (i+1) - F i i)) + F 0 0 - F L L := by
  induction L with
  | zero => simp
  | succ L ih =>
    rw [Finset.sum_range_succ, Finset.sum_range_succ, ih]
    ring

/-- Per-coordinate payload bound, including the header allowance. -/
theorem mark (b c m a g d z q : ℝ) (hm : 0 < m) (hg : 0 < g)
    (short : b*a = g*z) (level : g*d = c)
    (price : m*(a+(1-a)*(1+b)+g*q) / 2 ≤ 3 + m*(1+b+c)/2) :
    q ≤ d + z + 6 / (m*g) := by
  have h := mul_pos hm hg
  apply le_of_mul_le_mul_left _ h
  rw [mul_add, mul_div_cancel₀ _ h.ne']
  linear_combination 2 * price + m * short - m * level

/-- The derivative cost for a smaller fraction of long nonrequests
    is strictly smaller. The logarithm here is natural. -/
theorem growth (a x y : ℝ) (ha : 0 < a) (hx : 0 < x) (hxy : x < y) :
    x * Real.log (1+a/x) < y * Real.log (1+a/y) := by
  have hy := hx.trans hxy
  have hx' : 0 < 1+a/x := by positivity
  have hy' : 0 < 1+a/y := by positivity
  have h := Real.log_le_sub_one_of_pos (div_pos hx' hy')
  rw [Real.log_div hx'.ne' hy'.ne'] at h
  have l := Real.log_lt_sub_one_of_pos (one_div_pos.mpr hy')
    (by intro E; rw [one_div, inv_eq_one] at E; linarith [div_pos ha hy])
  rw [Real.log_div one_ne_zero hy'.ne', Real.log_one] at l
  have e : x*((1+a/x)/(1+a/y)-1)+(y-x)*(1/(1+a/y)-1) = 0 := by
    field_simp
    ring
  linarith only [mul_le_mul_of_nonneg_left h hx.le,
    mul_lt_mul_of_pos_left l (sub_pos.mpr hxy), e]

#print axioms shift
#print axioms mark
#print axioms growth
end ManyLaws
