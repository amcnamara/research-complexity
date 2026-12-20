import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Algebra.Order.BigOperators.Ring.Finset

namespace InterleavedTotal

/-- Bessel applied on the exceptional set. The squared threshold is e.
M is a diagonal bound and D bounds the squared norm of the product. -/
theorem exceptional (h e M D r : ℝ) (hh : 0 < h) (hr : 2*D*r ≤ e)
    (hcs : h^2*e ≤ D*(h*M+h^2*r)) :
    h*e ≤ 2*D*M := by
  have hmul := mul_le_mul_of_nonneg_left hr (sq_nonneg h)
  apply le_of_mul_le_mul_left _ hh
  linarith

/-- A moment update for good and exceptional continuations. -/
theorem update (g b p z U : ℝ) (hg : 0 ≤ g) (hp : 0 ≤ p)
    (hz : 0 ≤ z) (hb : b ≤ U) :
    (1-p)*g*z + p*b*z ≤ (g+p*U)*z := by
  apply le_trans (b := ((1-p)*g + p*b)*z)
  · exact le_of_eq (by ring)
  · exact mul_le_mul_of_nonneg_right (by nlinarith) hz

/-- Splitting a likelihood check at an adaptive child. -/
theorem firstExit {ι : Type*} (S : Finset ι) (w : ι → ℝ) (q : ℝ)
    (h : ∀ i ∈ S, w i ≤ q) :
    (∑ i ∈ S, w i) ≤ S.card * q := by
  calc
    _ ≤ ∑ _i ∈ S, q := Finset.sum_le_sum h
    _ = _ := by simp

/-- Rectangle regularity multiplies without conditioning ratios. -/
theorem rectangleStep (a b c d : ℝ) (ha : 0 ≤ a) (hd : 0 ≤ d)
    (hac : a ≤ c) (hbd : b ≤ d) : a*b ≤ c*d :=
  (mul_le_mul_of_nonneg_left hbd ha).trans (mul_le_mul_of_nonneg_right hac hd)

#print axioms exceptional
#print axioms update
#print axioms firstExit
#print axioms rectangleStep
end InterleavedTotal
