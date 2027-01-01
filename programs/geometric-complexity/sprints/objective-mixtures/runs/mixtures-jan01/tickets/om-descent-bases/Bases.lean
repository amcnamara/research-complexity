import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset

/-! The separation step at one cell. The functions evaluated at the
other mixtures need have no sign, except on the forced rays. -/

namespace MixtureBases
open Finset
variable {X I : Type*} [Fintype I]
variable (g : X → X → ℝ) (h : X → I → ℝ) (l : I → X → ℝ)
  (hn : ∀ x i, 0 ≤ h x i)
  (decomp : ∀ x y, ∑ i, h x i * l i y = g x y)
  (diag : ∀ x, g x x = 0) (off : ∀ x y, x ≠ y → 0 < g x y)

include hn decomp diag off in
theorem separate (S : Set X)
    (ray : ∀ x ∈ S, ∀ i, 0 < h x i → ∃ c : ℝ, 0 ≤ c ∧ ∀ t, l i t = c * g x t)
    (y z : X) (hy : y ∉ S) (hz : y ≠ z) :
    ∃ i, 0 < h y i ∧ ∀ x ∈ S, h x i = 0 := by
  classical
  by_contra! hc
  have active (i : I) (hi : 0 < h y i) :
      0 < l i y ∨ ∀ t, l i t = 0 := by
    obtain ⟨x, hx, hxi⟩ := hc i hi
    obtain ⟨c, hcn, he⟩ := ray x hx i (lt_of_le_of_ne (hn x i) (Ne.symm hxi))
    rcases hcn.eq_or_lt with rfl | hp
    · right
      intro t
      rw [he, zero_mul]
    · left
      rw [he]
      exact mul_pos hp (off x y (by rintro rfl; contradiction))
  have nneg (i : I) (_ : i ∈ (univ : Finset I)) : 0 ≤ h y i * l i y := by
    rcases (hn y i).eq_or_lt with he | hp
    · rw [← he, zero_mul]
    rcases active i hp with pos | zero
    · exact (mul_pos hp pos).le
    rw [zero, mul_zero]
  have kill := (sum_eq_zero_iff_of_nonneg nneg).mp ((decomp y y).trans (diag y))
  have hz' : ∑ i, h y i * l i z = 0 := by
    apply sum_eq_zero
    intro i hi
    rcases (hn y i).eq_or_lt with he | hp
    · rw [← he, zero_mul]
    rcases active i hp with pos | zero
    · exact ((mul_pos hp pos).ne' (kill i hi)).elim
    rw [zero, mul_zero]
  exact (off y z hz).ne' ((decomp y z).symm.trans hz')

#print axioms separate
end MixtureBases
