import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace QuadraticCheck
open Finset

/-- Per-word domination after removing labels below 1/h and words
above h times uniform. The overlap posterior stays unnormalized. -/
theorem retained (p u mix w a h : ℝ) (hh : 0 < h)
    (ha : 0 ≤ a) (hw : 1 ≤ h*w) (hm : w*a ≤ mix)
    (hp : mix ≤ p) (htrim : p ≤ h*u) :
    a ≤ h^2*u := by
  calc
    a = 1*a := (one_mul a).symm
    _ ≤ h*w*a := mul_le_mul_of_nonneg_right hw ha
    _ = h*(w*a) := mul_assoc _ _ _
    _ ≤ h*(h*u) := mul_le_mul_of_nonneg_left (hm.trans (hp.trans htrim)) hh.le
    _ = _ := by ring

/-- Charge the exceptional set to the uniform law and the remaining
event to the uncut proposal. All measures here are subprobabilities. -/
theorem split {Ω : Type*} (bad good : Finset Ω) (u a q : Ω → ℝ)
    (h c : ℝ) (hb : ∀ x ∈ bad, a x ≤ h^4 * u x)
    (hg : ∀ x ∈ good, a x ≤ q x)
    (hq : ∑ x ∈ good, q x ≤ c) :
    (∑ x ∈ bad, a x) + ∑ x ∈ good, a x ≤ h^4 * ∑ x ∈ bad, u x + c := by
  rw [Finset.mul_sum]
  exact add_le_add (sum_le_sum hb) ((sum_le_sum hg).trans hq)

#print axioms retained
#print axioms split
end QuadraticCheck
