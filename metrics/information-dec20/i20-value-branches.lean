import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace ValueBranches

/-- One-sided cell bounds and a lower bound on the total
    force two-sided entry control, even for a single bad cell. -/
theorem entry {ι : Type} [Fintype ι] (h m : ι → ℝ) (e d : ℝ) (i : ι) (he : 0 ≤ e)
    (upper : ∀ j, m j ≤ h j + e)
    (total : (∑ j, h j) - (∑ j, m j) ≤ d) :
    h i - m i ≤ (Fintype.card ι : ℝ)*e + d := by
  have one : h i + e - m i ≤ ∑ j, (h j + e - m j) := by
    exact Finset.single_le_sum (f := fun j => h j + e - m j)
      (fun j _ => sub_nonneg.mpr (upper j)) (Finset.mem_univ i)
  rw [Finset.sum_sub_distrib, Finset.sum_add_distrib, Finset.sum_const,
      Finset.card_univ, nsmul_eq_mul] at one
  linarith

/-- A rank-deficient Gram matrix cannot approximate the equicorrelation
    matrix this closely. The caller supplies a nonzero null vector,
    its squared norm, and the perturbation bound on its quadratic form. -/
theorem coercive (r b n err q sum : ℝ) (positive : 0 < n)
    (base : r ≤ b) (gap : err < r)
    (quadratic : r*n+(b-r)*sum^2-q ≤ err*n) :
    0 < q := by
  nlinarith only [quadratic, mul_nonneg (sub_nonneg.mpr base) (sq_nonneg sum),
    mul_pos (sub_pos.mpr gap) positive]

theorem slope (v w d x e : ℝ) (weight : 1/2 ≤ d)
    (err : 0 ≤ e) (cut : x + (v-w)*d ≤ x+e) :
    v ≤ w + 2*e := by
  by_contra! h
  nlinarith only [cut, h, mul_nonneg
    (show 0 ≤ v-w by linarith) (sub_nonneg.mpr weight)]

#print axioms entry
#print axioms coercive
#print axioms slope
end ValueBranches
