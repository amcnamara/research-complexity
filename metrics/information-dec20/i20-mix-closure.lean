import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

open Finset
namespace ClosureMix

/-- Signed basis correction in (5), evaluated at one local input.
The residual e_j is in the span of v_l by the hypothesis on u. -/
theorem correction {ι : Type} [Fintype ι] (u b s : ℝ)
    (v e t l : ι → ℝ)
    (scale : b * ∑ i, (t i)^2 = s)
    (shape : ∀ i, v i = t i*u + e i)
    (span : ∑ i, l i * v i = u) :
    (∑ i, b*(v i)^2) - s*u^2 =
    ∑ i, b*(2*v i*e i - e i*(v i - t i*∑ j, l j * v j)) := by
  rw [← scale, mul_sum, sum_mul, ← sum_sub_distrib, span]
  apply sum_congr rfl
  intro i _
  rw [shape i]
  ring

/-- If a covolume minimizer and an isometric image both have
volume m, the volume of their sum cannot exceed m. -/
theorem minimum (m cap meet : ℝ) (pos : 0 < m) (small : m ≤ meet)
    (vol : cap * meet ≤ m * m) : cap ≤ m := by
  by_contra! big
  have h : m*m < cap*m := mul_lt_mul_of_pos_right big pos
  exact (not_le_of_gt h) ((mul_le_mul_of_nonneg_left small (pos.trans big).le).trans vol)

/-- Two successive layers: x² = 1 and y² = x z.
The inserted penalties leave precisely y w plus a harmless constant. -/
theorem twoLayers (x y z w a b : ℝ) (hx : x^2 = 1) (hy : y^2 = x*z) :
    a*x^2 + b*y^2 + x*(-b*z) + y*w = a + y*w := by
  rw [hx, hy]
  ring

#print axioms correction
#print axioms minimum
#print axioms twoLayers
end ClosureMix
