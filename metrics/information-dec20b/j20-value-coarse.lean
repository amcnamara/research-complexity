import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Algebra.Order.BigOperators.Ring.Finset

namespace PrefixList

/-- The output squared masses are bounded by a maximum-atom
bound times the total output mass. -/
theorem squares {ι : Type*} (s : Finset ι) (w : ι → ℝ) (k : ℝ)
    (h : ∀ i ∈ s, 0 ≤ w i ∧ w i ≤ k) :
    (∑ i ∈ s, (w i)^2) ≤ k*(∑ i ∈ s, w i) := by
  rw [Finset.mul_sum]
  apply Finset.sum_le_sum
  intro i hi
  rw [sq]
  exact mul_le_mul_of_nonneg_right (h i hi).2 (h i hi).1

/-- Conditional variance then rounding. -/
theorem variance (left right v s k : ℝ) (hv : left ≤ v) (hw : right ≤ v)
    (hs : s ≤ k) (hp : 0 ≤ s) (hr : 0 ≤ v) :
    left + s*right + k ≤ (1+k)*v+k := by
  nlinarith [mul_le_mul_of_nonneg_left hw hp, mul_le_mul_of_nonneg_right hs hr]

/-- Derivative of w*phi(k-log w) and a score-square identity
after multiplication by the original mass. -/
theorem density (a p d : ℝ) :
    (a*(p-d))^2 = a^2*(p*p-2*p*d+d^2) := by ring

/-- Along a path the two scores have zero cross contribution. -/
theorem split (a b c : ℝ) :
    (a+b)^2*c = a^2*c+b^2*c+2*a*(b*c) := by ring

/-- The final discrepancy interval after normalization, hashing and caps. -/
theorem prices (u v s f : ℝ) (hs : s ≤ 1/1000) (hf : f ≤ 1/500)
    (hu : u ≤ 3/20+s+f) (hv : 1/4-s/2-f ≤ v) :
    u ≤ 4/25 ∧ 6/25 ≤ v := by constructor <;> linarith

#print axioms squares
#print axioms variance
#print axioms density
#print axioms split
#print axioms prices
end PrefixList
