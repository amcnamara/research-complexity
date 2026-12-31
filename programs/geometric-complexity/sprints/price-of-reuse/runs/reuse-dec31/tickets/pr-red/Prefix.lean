import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! A product dominated by every entry on one residual prefix group. -/
namespace PrefixCover
variable {I : Type} {A : I → I → ℝ} {c : I → ℝ} {M : ℝ}

noncomputable def right (A : I → I → ℝ) (c : I → ℝ) (j : I) : ℝ := A j j / (2 * c j)

theorem cover (hc : ∀ i, 0 < c i) (hd : ∀ i, 0 ≤ A i i)
    (hw : ∀ j, A j j ≤ 2 * M * c j)
    (hx : ∀ i j, (c i = c j ∧ A i j = A j j) ∨ M * c i ≤ A i j) :
    (∀ j, 0 ≤ right A c j) ∧
    (∀ i j, c i * right A c j ≤ A i j) ∧
    (∀ i, 2 * (c i * right A c i) = A i i) := by
  have hdiag : ∀ i, 2 * (c i * right A c i) = A i i := by
    intro i
    rw [← mul_assoc, right, mul_div_cancel₀ _ (mul_pos (by norm_num) (hc i)).ne']
  refine ⟨fun j => div_nonneg (hd j) (mul_pos (by norm_num) (hc j)).le, ?_, hdiag⟩
  intro i j
  rcases hx i j with ⟨h, h'⟩ | h
  · rw [h, h']
    linarith only [hdiag j, hd j]
  · have hu : right A c j ≤ M := by
      apply (div_le_iff₀ (mul_pos (by norm_num) (hc j))).mpr
      linarith only [hw j]
    exact (mul_le_mul_of_nonneg_left hu (hc i).le).trans (by rw [mul_comm]; exact h)

theorem cancel (v : ℝ) :
    v + 2 * (-v/2) = 0 ∧ 2*v + 4 * (-v/2) = 0 := by
  constructor <;> ring

#print axioms cover
#print axioms cancel
end PrefixCover
