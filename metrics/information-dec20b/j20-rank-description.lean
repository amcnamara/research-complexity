import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Algebra.BigOperators.Ring.Finset

namespace Description
open Finset

/-- The determinant perturbation is absorbed by the short-row weights.
    L stands for r!, a for a signed coefficient. -/
theorem absorb (d L r h a : ℝ) (hd : 0 < d) (hr : 0 < r)
    (hh : h*r*L = d) (ha : -h*L ≤ d*a) : 0 ≤ 1/r+a := by
  have hpos := mul_pos hd hr
  apply nonneg_of_mul_nonneg_right _ hpos
  rw [mul_add, mul_one_div, mul_div_cancel_right₀ _ hr.ne']
  nlinarith only [mul_le_mul_of_nonneg_left ha hr.le, hh]

/-- Observed block margin tested on any dual functional nonnegative
    on the clean cone. p*z is the unnormalized update, t the skip,
    a the stationary point, a+u any inner cube point. -/
theorem buffer (p z w t a u : ℝ)
    (hp : p ≤ 1) (hz : 0 ≤ z) (hw : 0 ≤ w)
    (hobs : w*t ≤ p*z) (hskip : a ≤ 2*t) (hc : 0 ≤ a+u) :
    0 ≤ z + w/2*u := by
  nlinarith only [hobs, mul_le_mul_of_nonneg_right hp hz,
    mul_le_mul_of_nonneg_left hskip hw, mul_nonneg hw hc]

/-- The two coordinate choices give the exact mean. -/
theorem grid (M j f t : ℝ) (hm : 0 < M) (ht : M*t = j+f) :
    (1-f)*(j/M)+f*((j+1)/M)=t := by
  field_simp
  nlinarith only [ht]

/-- Passing from a mixture of grid points through one observed block
    propagates every linear functional of the weighted future. -/
theorem propagate {ι κ : Type*} [Fintype ι] [Fintype κ]
    (w b : ι → ℝ) (p : ι → κ → ℝ) (v : κ → ℝ) (t : ι → ℝ)
    (h : ∀ i, b i * ∑ j, p i j * v j = t i) :
    ∑ j, (∑ i, w i * b i * p i j) * v j = ∑ i, w i * t i := by
  simp only [sum_mul]
  rw [sum_comm]
  refine sum_congr rfl ?_
  intro i _
  rw [← h i]
  simp only [mul_sum, mul_assoc]

#print axioms absorb
#print axioms buffer
#print axioms grid
#print axioms propagate
end Description
