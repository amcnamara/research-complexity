import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SignedHistogram
open Finset

/-- The domination constant after deducting some of a positive layer. -/
theorem variation (p z : ℝ) (hp : 0 ≤ p) (hz : z ≤ 3*p/4) :
    0 ≤ p-z ∧ p+z ≤ 7*(p-z) := by
  constructor <;> linarith

/-- The residual conditional expectation restores the prescribed total. -/
theorem restore (fixed total slots : ℝ) (h : 0 < slots) :
    fixed + slots * ((total-fixed) / slots) = total := by
  rw [mul_div_cancel₀ _ h.ne']
  ring

/-- Bound the collision product without exponentials. -/
theorem productBound {ι : Type} (s : Finset ι) (e : ι → ℝ)
    (he : ∀ i, 0 ≤ e i) :
    (∏ i ∈ s, (1+e i)) * (1 - ∑ i ∈ s, e i) ≤ 1 := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | @insert i s hi ih =>
    rw [prod_insert hi, sum_insert hi]
    have hs : 0 ≤ ∑ j ∈ s, e j := sum_nonneg fun j _ => he j
    have hp : 0 ≤ ∏ j ∈ s, (1+e j) :=
      prod_nonneg fun j _ => add_nonneg zero_le_one (he j)
    have hh := mul_nonneg hp (mul_nonneg (he i) (add_nonneg (he i) hs))
    linarith only [hh, ih]

/-- J is the set of draws at which a collision correction is used. Each
    contribution folds together all choices of the earlier draw it matches. -/
theorem collision {ι : Type} (s : Finset ι) (e : ι → ℝ)
    (v : Finset ι → ℝ) (M : ℝ) (hM : 0 ≤ M) (he : ∀ i, 0 ≤ e i)
    (hs : ∑ i ∈ s, e i ≤ 1/3) (h0 : v ∅ = M)
    (h : ∀ J ∈ s.powerset, |v J| ≤ M * ∏ i ∈ J, e i) :
    M / 2 ≤ ∑ J ∈ s.powerset, v J := by
  classical
  have hp : 0 ≤ ∏ j ∈ s, (1+e j) :=
    prod_nonneg fun j _ => add_nonneg zero_le_one (he j)
  have hu : ∏ j ∈ s, (1+e j) ≤ 3/2 := by
    linarith only [productBound s e he, mul_le_mul_of_nonneg_left hs hp]
  have hv : (∑ J ∈ s.powerset, (if J = ∅ then 2*M else 0)) ≤
      ∑ J ∈ s.powerset, (v J + M * ∏ j ∈ J, e j) := by
    refine sum_le_sum ?_
    intro J hJ
    by_cases hj : J = ∅
    · subst J
      simp only [↓reduceIte, prod_empty, mul_one, h0]
      linarith
    · rw [if_neg hj]
      linarith only [(abs_le.mp (h J hJ)).1]
  rw [sum_add_distrib, ← mul_sum, ← prod_one_add] at hv
  simp only [sum_ite_eq', empty_mem_powerset, ↓reduceIte] at hv
  linarith only [hv, mul_le_mul_of_nonneg_left hu hM]

/-- Orthogonal splitting along a stabilizer average of a least Rayleigh vector.
    A nonzero invariant component cannot have nonnegative quadratic reading
    if the least Rayleigh value is negative. -/
theorem compression (lo massA massB valA valB : ℝ)
    (hA : 0 < massA) (hB : lo*massB ≤ valB)
    (hs : valA + valB = lo*(massA+massB)) (h : 0 ≤ valA) :
    0 ≤ lo := by
  apply le_of_mul_le_mul_right _ hA
  linarith

#print axioms variation
#print axioms restore
#print axioms productBound
#print axioms collision
#print axioms compression
end SignedHistogram
