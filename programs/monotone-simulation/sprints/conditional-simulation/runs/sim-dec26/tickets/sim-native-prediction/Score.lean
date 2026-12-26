import Mathlib.Data.Real.Sqrt
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-! Score iteration and the cyclic matching test. -/
namespace TotalScore
open Finset
variable {ι : Type*}

/-- Weighted cylinder mass w includes the fair probability of the pattern.
p gives the residual event mass on that cylinder. -/
theorem cylinder_count (s : Finset ι) (w p : ι → ℝ)
    {α bound cost mass : ℝ} (pos : 0 < α) (nb : 0 ≤ bound)
    (nw : ∀ i ∈ s, 0 ≤ w i) (limit : ∀ i ∈ s, p i ≤ bound)
    (budget : ∑ i ∈ s, w i ≤ cost * α)
    (success : α * mass ≤ ∑ i ∈ s, w i * p i) :
    mass ≤ cost * bound := by
  apply le_of_mul_le_mul_left _ pos
  calc
    _ ≤ ∑ i ∈ s, w i * p i := success
    _ ≤ ∑ i ∈ s, w i * bound := sum_le_sum fun i hi =>
      mul_le_mul_of_nonneg_left (limit i hi) (nw i hi)
    _ ≤ cost * α * bound := by
      rw [← sum_mul]
      exact mul_le_mul_of_nonneg_right budget nb
    _ = _ := by ring

/-- A deficient partner at the next active block is also available at the
previous block if the shifted index stays in the matching range. -/
theorem forced {s r j j' gap partner : ℕ}
    (low : partner < r + j')
    (high : ∀ l < s, r+j ≥ r+l ∨ partner ≥ r+l ∨ l ≠ gap+j')
    (fits : gap + j' < s) : j ≥ gap + j' := by
  have h := high (gap+j') fits
  omega

/-- Pointwise estimate for the positive part of a change. -/
theorem up_cost {j j' s h gap : ℝ}
    (nj : 0 ≤ j) (js : j' ≤ s) (ns : 0 ≤ s)
    (nh : 0 ≤ h) (ng : 0 ≤ gap)
    (rule : gap + j' < s → gap + j' ≤ j) :
    h * max 0 (j'-j) ≤ s * (gap + h * (if s-h ≤ j' then 1 else 0)) := by
  by_cases rise : j < j'
  · rw [max_eq_right (by linarith : 0 ≤ j' - j)]
    have b : j'-j ≤ s := by linarith
    have full : s ≤ gap + j' := by
      by_contra! ht
      linarith [rule ht]
    have q := mul_le_mul_of_nonneg_left b nh
    split
    · nlinarith [mul_nonneg ns ng]
    · nlinarith [mul_le_mul_of_nonneg_left (show h ≤ gap by linarith) ns]
  · rw [max_eq_left (by linarith : j'-j ≤ 0), mul_zero]
    split <;> positivity

/-- Summation on a closed cycle. The top indicator is a real zero or one. -/
theorem variation (steps : Finset ι) (diff gap top : ι → ℝ)
    {s b h : ℝ} (ns : 0 ≤ s)
    (up : ∀ i ∈ steps, h * max 0 (diff i) ≤ s * (gap i + h * top i))
    (closed : ∑ i ∈ steps, diff i = 0)
    (length : ∑ i ∈ steps, gap i = b)
    (few : h * ∑ i ∈ steps, top i ≤ b) :
    h * ∑ i ∈ steps, |diff i| ≤ 4*s*b := by
  have q := sum_le_sum up
  rw [← mul_sum, ← mul_sum, sum_add_distrib, ← mul_sum, length] at q
  have a : ∑ i ∈ steps, |diff i| = 2 * ∑ i ∈ steps, max 0 (diff i) := by
    calc
      _ = ∑ i ∈ steps, (2 * max 0 (diff i) - diff i) := by
        refine sum_congr rfl fun i _ => ?_
        rcases le_total 0 (diff i) with hn | hn
        · rw [abs_of_nonneg hn, max_eq_right hn]; ring
        · rw [abs_of_nonpos hn, max_eq_left hn]; ring
      _ = _ := by rw [sum_sub_distrib, ← mul_sum, closed, sub_zero]
  rw [a]
  nlinarith [mul_le_mul_of_nonneg_left few ns]

#print axioms cylinder_count
#print axioms forced
#print axioms up_cost
#print axioms variation
end TotalScore
