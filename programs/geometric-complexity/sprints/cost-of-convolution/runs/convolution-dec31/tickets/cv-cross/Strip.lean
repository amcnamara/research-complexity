import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Local checks for the cross-polytope chart test. The choice of cells and
their incidences, and the measure comparison, are geometric hypotheses. -/

namespace Strip

/-- Opposite sign on one common coordinate and equal sign on another are
incompatible even when representatives can be scaled independently. -/
theorem incompatible {p q x y : ℝ}
    (hx : 0 < p * x) (hy : 0 < p * y)
    (kx : 0 < q * x) (ky : 0 < q * (-y)) : False := by
  nlinarith only [mul_pos hx ky, mul_pos hy kx]

/-- The height remaining after subtracting the hats at the bottom vertices
of a prism simplex. The identity holds on faces and on the top as well. -/
theorem prism {I : Type*} (vertices : Finset I) (w t m : I → ℝ) (c : ℝ)
    (levels : ∀ i ∈ vertices, t i = 0 ∨ t i = m i) :
    (∑ i ∈ vertices, w i * (c * m i)) -
      (∑ i ∈ vertices, w i * (if t i = 0 then c * m i else 0)) =
    c * ∑ i ∈ vertices, w i * t i := by
  rw [← Finset.sum_sub_distrib, Finset.mul_sum]
  refine Finset.sum_congr rfl ?_
  intro i hi
  by_cases h : t i = 0
  · simp [h]
  · rw [if_neg h, (levels i hi).resolve_left h]
    ring

/-- A coordinate of a point of the later simplex is strictly inside the
earlier base after renormalization. -/
theorem interior {d s x : ℝ} (hd : 0 < d) (hs : 0 < s) (bound : s ≤ 2 * d)
    (hx : 1 / 2 ≤ x) : 1 / (8 * d) < x / s := by
  rw [div_lt_div_iff₀ (by positivity : 0 < 8 * d) hs]
  nlinarith [mul_le_mul_of_nonneg_right hx hd.le]

/-- In the open box every rescaled transverse magnitude is smaller than
the rescaled first coordinate. In the preceding strip the reverse strict
comparison holds at a different dominant coordinate. -/
theorem threshold {s x : ℝ} (hs : 0 < s) :
    x / s < 1 / s ↔ x < 1 := div_lt_div_iff_of_pos_right hs

#print axioms incompatible
#print axioms prism
#print axioms interior
#print axioms threshold

end Strip
