import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace MixtureMinimumRows
open Finset

/-- The same word attains the row minimum under any affine interpolation,
including a signed one. -/
theorem affine_min {Z X : Type} [Fintype Z] (p a : Z → ℝ) (g : X → ℝ)
    (x0 x : X) (h : ∑ z, p z = 1) (h0 : g x0 ≤ g x) :
    (∑ z, p z * (a z + g x0)) ≤ ∑ z, p z * (a z + g x) := by
  simp only [mul_add, sum_add_distrib, ← sum_mul, h, one_mul]
  exact add_le_add_left h0 _

/-- At a fixed word the mixture of row minima is a lower bound. -/
theorem lower {J : Type} [Fintype J] (w m r : J → ℝ)
    (hw : ∀ j, 0 ≤ w j) (hm : ∀ j, m j ≤ r j) :
    ∑ j, w j * m j ≤ ∑ j, w j * r j := by
  exact sum_le_sum fun j _ => mul_le_mul_of_nonneg_left (hm j) (hw j)

/-- At a zero contact, every ray with positive coefficient has zero
loss on that column. -/
theorem zero_contact {J : Type} [Fintype J] (w r : J → ℝ)
    (hw : ∀ j, 0 ≤ w j) (hr : ∀ j, 0 ≤ r j)
    (hz : ∑ j, w j * r j = 0) (j : J) (hp : 0 < w j) : r j = 0 := by
  have h := (sum_eq_zero_iff_of_nonneg (s := univ)
    (f := fun i => w i * r i) (fun i _ => mul_nonneg (hw i) (hr i))).mp hz j
    (mem_univ j)
  exact (mul_eq_zero.mp h).resolve_left hp.ne'

/-- A common translation of the columns below each old zero word
pays all rows whose loss drop stays within that translation. -/
theorem baseline {J : Type} [Fintype J] (w f l : J → ℝ) (d : ℝ)
    (h : d ≤ ∑ j, w j * l j) :
    (∑ j, w j * f j) - d =
      (∑ j, w j * (f j - l j)) + ((∑ j, w j * l j) - d) ∧
      0 ≤ (∑ j, w j * l j) - d := by
  simp only [mul_sub, sum_sub_distrib]
  constructor <;> linarith

#print axioms affine_min
#print axioms lower
#print axioms zero_contact
#print axioms baseline
end MixtureMinimumRows
