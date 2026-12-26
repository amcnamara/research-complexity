import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SourceSample

open Finset

variable {ι : Type*}

/-- Replacing one entry by an endpoint lottery only raises the
expected positive part. Apply with opposite signs on the two sides. -/
theorem bernoulliStep (x a d : ℝ) (lo : 0 ≤ x) (hi : x ≤ 1) :
    max (a+d*x) 0 ≤ (1-x)*max a 0 + x*max (a+d) 0 := by
  have hx : 0 ≤ 1-x := sub_nonneg.mpr hi
  apply max_le
  · calc
      _ = (1-x)*a + x*(a+d) := by ring
      _ ≤ _ := add_le_add (mul_le_mul_of_nonneg_left (le_max_left _ _) hx)
        (mul_le_mul_of_nonneg_left (le_max_left _ _) lo)
  · exact add_nonneg (mul_nonneg hx (le_max_right _ _))
      (mul_nonneg lo (le_max_right _ _))

/-- The difference of equal-bias independent bits is a lazy walk.
The fair bias is worst for the positive part with any fixed offset. -/
theorem lazyStep (p z : ℝ) :
    p*(1-p)*(max (z+1) 0 + max (z-1) 0) + (1-2*p*(1-p))*max z 0 ≤
       (max (z+1) 0 + max (z-1) 0)/4 + max z 0/2 := by
  have h : 2 * max z 0 ≤ max (z+1) 0 + max (z-1) 0 := by
    rcases max_choice z 0 with hz|hz
    · rw [hz]
      linarith only [le_max_left (z+1) (0:ℝ), le_max_left (z-1) (0:ℝ)]
    · rw [hz]
      linarith only [le_max_right (z+1) (0:ℝ), le_max_right (z-1) (0:ℝ)]
  have pos := mul_nonneg (sq_nonneg (p-1/2)) (sub_nonneg.mpr h)
  linarith only [pos]

/-- The loss when the true order of the two means is positive uses
the reverse difference of the sampled means. -/
theorem reverse (s : Finset ι) (w d : ι → ℝ) (hd : 0 ≤ ∑ i ∈ s, w i * d i) :
    (∑ i ∈ s, w i * max (d i) 0) - max (∑ i ∈ s, w i * d i) 0 =
      ∑ i ∈ s, w i * max (-d i) 0 := by
  rw [max_eq_left hd, ← sum_sub_distrib]
  apply sum_congr rfl
  intro i _
  rcases le_total (d i) 0 with h|h
  · rw [max_eq_right h, max_eq_left (neg_nonneg.mpr h)]
    ring
  · rw [max_eq_left h, max_eq_right (neg_nonpos.mpr h)]
    ring

/-- For every choice of columns averaging errors costs only their mean. -/
theorem average (s : Finset ι) (w x y : ι → ℝ) (d : ℝ)
    (h : ∑ i ∈ s, w i = 1) (pos : ∀ i ∈ s, 0 ≤ w i)
    (hi : ∀ i ∈ s, x i ≤ y i + d) :
    (∑ i ∈ s, w i * x i) ≤ (∑ i ∈ s, w i * y i) + d := by
  have a := sum_le_sum (s := s)
    (fun i hmem => mul_le_mul_of_nonneg_left (hi i hmem) (pos i hmem))
  simp_rw [mul_add, sum_add_distrib, ← sum_mul, h, one_mul] at a
  exact a

#print axioms bernoulliStep
#print axioms lazyStep
#print axioms reverse
#print axioms average

end SourceSample
