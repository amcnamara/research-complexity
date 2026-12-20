import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Algebra.Order.Ring.Abs
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open scoped RealInnerProductSpace
namespace RepresentativeReview
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- A support net on an exterior sphere loses at most the squared
half-spacing divided by the minimum radial travel. -/
theorem gap (h u v : E) (a b R r : ℝ)
    (positive : 0 < R) (travel : R ≤ a) (hb : 0 ≤ b)
    (first : 0 ≤ ⟪u,h⟫) (second : ⟪v,h⟫ ≤ 0)
    (near : ‖h + a • u - b • v‖ ≤ 2*r) :
    ⟪u,h⟫ ≤ r^2 / R := by
  have h₁ := (real_inner_le_norm (h + a • u - b • v) h).trans
    (mul_le_mul_of_nonneg_right near (norm_nonneg _))
  rw [inner_sub_left, inner_add_left, real_inner_self_eq_norm_sq,
    real_inner_smul_left, real_inner_smul_left] at h₁
  apply (le_div_iff₀ positive).mpr
  linarith only [h₁, mul_le_mul_of_nonneg_right travel first,
    mul_nonpos_of_nonneg_of_nonpos hb second, sq_nonneg (‖h‖ - r)]

/-- Scaled shell volume, with the packing radius taken as unit. -/
theorem shell (x : ℝ) (hx : 1 ≤ x) (n : ℕ) :
    (x+1)^n - (x-1)^n ≤ 2*(n : ℝ)*(x+1)^(n-1) := by
  have h := abs_pow_sub_pow_le (a := x+1) (b := x-1) (n := n)
  rw [show x+1-(x-1) = 2 by ring, abs_of_pos (by norm_num : (0:ℝ) < 2),
      abs_of_nonneg (show 0 ≤ x+1 by linarith), abs_of_nonneg (sub_nonneg.mpr hx),
      max_eq_left (by linarith : x-1 ≤ x+1)] at h
  exact (le_abs_self _).trans h

#print axioms gap
#print axioms shell
end RepresentativeReview
