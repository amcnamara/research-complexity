import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

namespace MixedViews

/-- Exact positivity test for a negative point reconstructed by interpolation.
    h is the reading at the negative point and x the level means. -/
theorem square {ι : Type*} (s : Finset ι) (a w x : ι → ℝ) (h : ℝ)
    (pos : ∀ i ∈ s, 0 < w i) (interp : ∑ i ∈ s, a i*x i = h)
    (budget : ∑ i ∈ s, (a i)^2 / w i ≤ 1) :
    0 ≤ (∑ i ∈ s, w i*(x i)^2) - h^2 := by
  have aux : 0 ≤ ∑ i ∈ s, (w i*(x i)^2 - 2*h*(a i*x i) + h^2*((a i)^2/w i)) := by
    apply Finset.sum_nonneg
    intro i hi
    have hw := pos i hi
    have he : w i*(x i)^2 - 2*h*(a i*x i) + h^2*((a i)^2/w i) =
        (w i*x i - h*a i)^2/w i := by
      field_simp
      ring
    rw [he]
    exact div_nonneg (sq_nonneg _) hw.le
  rw [Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum,
      ← Finset.mul_sum, interp] at aux
  nlinarith [mul_le_mul_of_nonneg_left budget (sq_nonneg h)]

theorem high_node (z : ℝ) (hz : 32 ≤ z) :
    4*z^2 ≤ 5*((z-1)*(z-2)) := by
  nlinarith [mul_nonneg (show 0 ≤ z-32 by linarith) (show 0 ≤ z by linarith)]

/-- A quadratic evaluated after turning on an exterior word. The difference
    from the previous word is affine in the two designated inside bits. -/
theorem relocate (A B C D E G : ℝ) :
    (A + D) - A =
    ((A+B+D+E)-(A+B)) + ((A+C+D+G)-(A+C)) -
    ((A+B+C+D+E+G)-(A+B+C)) := by ring

/-- The upper threshold at exterior degree one. -/
theorem one_error (n x w : ℝ) (hx : 0 ≤ x) (hw : x ≤ w)
    (h0 : 0 ≤ (n-1)*(n-2)) (h1 : 0 ≤ n*(n-1)) :
    0 ≤ (n-1)*(n-2)*w + 2*(n-1)*x := by
  nlinarith [mul_nonneg h0 (sub_nonneg.mpr hw), mul_nonneg h1 hx]

#print axioms square
#print axioms high_node
#print axioms relocate
#print axioms one_error

end MixedViews
