import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Field
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

namespace RestoredHistory

variable {α : Type} [DecidableEq α]

/-- A row of the maximal coupling. The two residual vectors have
equal total mass d. The zero-mass case needs no division premise. -/
noncomputable def cell (m f g : α → ℝ) (d : ℝ) (i j : α) : ℝ :=
  (if i = j then m i else 0) + f i * g j / d

theorem row [Fintype α] {m f g : α → ℝ} {d : ℝ} (i : α)
    (hf : ∀ j, 0 ≤ f j) (sf : ∑ j, f j = d) (sg : ∑ j, g j = d) :
    ∑ j, cell m f g d i j = m i + f i := by
  unfold cell
  rw [Finset.sum_add_distrib, ← Finset.sum_div, ← Finset.mul_sum, sg]
  by_cases h : d = 0
  · have hi : f i ≤ d := by
      rw [← sf]
      exact Finset.single_le_sum (fun j _ => hf j) (Finset.mem_univ i)
    have hz : f i = 0 := le_antisymm (hi.trans h.le) (hf i)
    simp [hz]
  · simp [mul_div_cancel_right₀ _ h]

theorem transpose (m f g : α → ℝ) (d : ℝ) (i j : α) :
    cell m f g d i j = cell m g f d j i := by
  by_cases h : i = j
  · subst j
    simp [cell, mul_comm]
  · simp [cell, h, Ne.symm h, mul_comm]

theorem diagonal (m f g : α → ℝ) (d : ℝ) (i : α) (disjoint : f i * g i = 0) :
    cell m f g d i i = m i := by
  simp [cell, disjoint]

/-- H(Z | J,Y') is at most the edit entropy plus H(Z | J,Y,Y').
Conditioning on X,J,Y,Y' leaves H(Z | X,J,Y) unchanged. -/
theorem leakage {new old cost x z x' z' joint : ℝ}
    (a : new = z' - x') (b : old = z - x)
    (c : z' ≤ cost + joint) (e : joint ≤ z) (f : x' ≥ x) :
    new ≤ cost + old := by
  linarith

/-- Both halves of the random history must approach minimum information. -/
theorem halves {r a b d : ℝ} (ha : r - d ≤ a) (hb : r - d ≤ b)
    (h : (a+b)/2 ≤ r + d) :
    a ≤ r + 3*d ∧ b ≤ r + 3*d := by
  constructor <;> linarith

#print axioms row
#print axioms transpose
#print axioms diagonal
#print axioms leakage
#print axioms halves
end RestoredHistory
