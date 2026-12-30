import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

namespace SparseShell
open Finset

/-- Apply this to the K+1 prefix evaluations, using the two consecutive
    prefixes differing by a coordinate of maximum magnitude. -/
theorem width {I : Type} [Fintype I] (x : I → ℝ) (top : ℝ)
    (h : ∀ i, x i ≤ top) (a b : I) :
    |x a - x b| ≤ Fintype.card I * top - ∑ i, x i := by
  have lower (j : I) : top - x j ≤ ∑ i, (top - x i) :=
    single_le_sum (f := fun i => top - x i)
      (fun i _ => sub_nonneg.mpr (h i)) (mem_univ j)
  have E : (∑ i, (top - x i)) = Fintype.card I * top - ∑ i, x i := by
    rw [sum_sub_distrib]
    simp
  rw [← E, abs_le]
  constructor <;> linarith [h a, h b, lower a, lower b]

/-- A boundary value after tilting is strictly above the center. We need
    only a lower affine support for the subtracted term at the center. -/
theorem margin (p p0 g g0 f f0 lin negLin radius count err : ℝ)
    (hn : 0 < count) (hgap : 2*err*count < radius)
    (hg : g0 + negLin ≤ g)
    (hf : radius ≤ count*(f - f0 - lin))
    (h0 : p0 - g0 - f0 ≤ err) (h1 : -err ≤ p - g - f) :
    p0 < p - (lin + negLin) := by
  have h : 2*err < f-f0-lin := by
    apply lt_of_mul_lt_mul_right _ hn.le
    linarith
  linarith

/-- A minimum cannot lie in the relative interior of an affine piece
    carrying a direction of nonzero residual slope. -/
theorem flat (d t : ℝ) (ht : 0 < t)
    (left : 0 ≤ -t*d) (right : 0 ≤ t*d) : d = 0 := by
  have h : t*d = 0 := by linarith
  exact (mul_eq_zero.mp h).resolve_left (ne_of_gt ht)

#print axioms width
#print axioms margin
#print axioms flat
end SparseShell
