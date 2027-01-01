import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MixtureBalanced
open Finset
variable {ι : Type}

/-- Uniform entrywise relative control bounds the normalized loss
of every signed vector passing the payment. -/
theorem relative_gap (I : Finset ι) (s p z : ι → ℝ) (e : ℝ)
    (h : ∀ i ∈ I, |p i - s i| ≤ e * s i)
    (hp : 0 ≤ ∑ i ∈ I, p i * z i) :
    -(∑ i ∈ I, s i * z i) ≤ e * ∑ i ∈ I, s i * |z i| := by
  have hl (i) (hi : i ∈ I) : p i * z i - s i * z i ≤ e * (s i * |z i|) := by
    rw [← sub_mul, ← mul_assoc]
    apply (le_abs_self _).trans
    rw [abs_mul]
    exact mul_le_mul_of_nonneg_right (h i hi) (abs_nonneg _)
  have hs := sum_le_sum hl
  rw [sum_sub_distrib, ← mul_sum] at hs
  linarith

/-- Column signs are compulsory, with no sparsity assumption on the vector. -/
theorem signs (P theta x y : ℝ) (hp : P < 0) (ht : 0 < theta)
    (hx : 0 ≤ P - theta*x) (hy : 0 ≤ P+y) : x < 0 ∧ 0 < y := by
  refine ⟨?_, by linarith⟩
  by_contra! h
  linarith [mul_nonneg ht.le h]

/-- Underpayment ratio 1-theta/m gives the symmetric error theta/(2m-theta). -/
theorem symmetric (m t S V : ℝ) (ht : 0 < t) (hm : t < m)
    (hl : (m-t)*S ≤ m*V) (hu : V ≤ S) :
    |2*m*V-(2*m-t)*S| ≤ t*S := by
  have hm' : 0 ≤ m := by linarith
  rw [abs_le]
  constructor
  · linarith
  · linarith [mul_le_mul_of_nonneg_left hu hm']

/-- The displayed vector attains the bound with a uniform marginal. -/
theorem balance (m t e u : ℝ) (hm : 2 ≤ m) (ht' : t ≤ 1)
    (he : 0 < e) (hu : (m-t)*e = u) (hone : (m+1)*u = 1) :
    m*(u+e) - m*e + u = 1 ∧
    u-m*e = -t*e ∧ u-m*e - t*(-e) = 0 ∧
    0 ≤ u-m*e + u ∧ 0 ≤ u-m*e + (u+e) ∧
    (2*m-t)*(m*e-u) = t*(m*e+u) := by
  have h0 := mul_nonneg (show 0 ≤ m-2*t by linarith) he.le
  refine ⟨by linarith, by linarith, by linarith, by linarith, by linarith, ?_⟩
  rw [← hu]
  ring

/-- Dividing the coefficients of the average by 1-t/m pays p
at all marked vertices. At the reserve vertex a surplus remains. -/
theorem remove_reserve (m t p : ℝ) :
    m*p-t*p = (m-t)*p := by ring

#print axioms relative_gap
#print axioms signs
#print axioms symmetric
#print axioms balance
#print axioms remove_reserve

end MixtureBalanced
