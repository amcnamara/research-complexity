import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace TagFaces
open Module

/-- In an even mask, the ones of the fixed bit choose the summands. -/
theorem tag {J : Type*} (s x y : J → ℝ) (ones : Finset J)
    (hy : ∀ j ∈ ones, y j = s j) :
    ∑ j ∈ ones, (x j + y j - s j) = ∑ j ∈ ones, x j := by
  apply Finset.sum_congr rfl
  intro j hj
  rw [hy j hj, add_sub_cancel_right]

/-- Setting one new bit at each of the remaining labels reads out all mass
    directions if its corresponding selector-bank columns have vanished. -/
theorem recoverMass {J : Type*} [DecidableEq J] (s : J → ℝ) (x : J → J → ℝ)
    (pins : ∀ t j, x t j = if j = t then s j else 0)
    (gone : ∀ t j, x t j = 0) : ∀ j, s j = 0 := by
  intro j
  simpa [gone] using (pins j j).symm

/-- On the projected directions at least one of two tag choices removes half
    the rank witnessed by their difference, regardless of a common coupling. -/
theorem chooseTag {E F : Type*} [AddCommGroup E] [Module ℝ E] [FiniteDimensional ℝ E]
    [AddCommGroup F] [Module ℝ F] [FiniteDimensional ℝ F]
    (a b : E →ₗ[ℝ] F) (r : ℕ) (hr : r ≤ finrank ℝ (LinearMap.range (a - b))) :
    2 * finrank ℝ (LinearMap.ker a) + r ≤ 2 * finrank ℝ E ∨
    2 * finrank ℝ (LinearMap.ker b) + r ≤ 2 * finrank ℝ E := by
  have sub : LinearMap.range (a - b) ≤ LinearMap.range a ⊔ LinearMap.range b := by
    rintro _ ⟨x, rfl⟩
    change a x - b x ∈ LinearMap.range a ⊔ LinearMap.range b
    exact Submodule.sub_mem _ (Submodule.mem_sup_left ⟨x, rfl⟩)
      (Submodule.mem_sup_right ⟨x, rfl⟩)
  have bound := hr.trans ((Submodule.finrank_mono sub).trans
    (Submodule.finrank_add_le_finrank_add_finrank _ _))
  have ea := a.finrank_range_add_finrank_ker
  have eb := b.finrank_range_add_finrank_ker
  omega

/-- Arithmetic for the two successive deletions of high-rank rows and dense columns. -/
theorem cleanFraction (δ u : ℝ) (h1 : δ ≤ 1)
    (h : u ≤ δ/4) :
    1 - δ ≤ (1 - δ/2) * (1 - u)^2 := by
  have p : 0 ≤ 1 - δ/2 := by linarith
  have a : 1 - δ/2 ≤ (1-u)^2 := by nlinarith [sq_nonneg u]
  nlinarith only [mul_le_mul_of_nonneg_left a p, sq_nonneg δ]

/-- Dimension budget for the greedy choices. -/
theorem steps (q r g l n : ℝ) (hg : 0 < g) (hl : 0 < l)
    (limit : 64*q*(2*q+1)*r ≤ g^2*l)
    (cost : n*(g*l) ≤ 16*q*(2*q+1)*r) : n ≤ g/4 := by
  apply le_of_mul_le_mul_right _ (mul_pos hg hl)
  linarith only [limit, cost]

#print axioms tag
#print axioms recoverMass
#print axioms chooseTag
#print axioms cleanFraction
#print axioms steps
end TagFaces
