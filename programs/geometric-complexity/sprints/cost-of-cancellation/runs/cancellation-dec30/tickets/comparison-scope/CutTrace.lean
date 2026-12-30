import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace CutTrace

/-- A request for all labels in f has a minimum unit cost m f.
Strictly increasing rewards make the minimizing requests exactly the
label sets of optimizers, including ties. Only observed labels enter P. -/
theorem optimal {C P : Type} [PartialOrder P]
    (tr : C → P) (cost : C → ℝ) (m reward : P → ℝ)
    (strict : StrictMono reward)
    (lower : ∀ x, m (tr x) ≤ cost x)
    (attain : ∀ f, ∃ x, f ≤ tr x ∧ cost x = m f)
    (f : P) (v : ℝ) :
    (m f - reward f = v ∧ ∀ g, v ≤ m g - reward g) ↔
    (∃ x, tr x = f ∧ cost x - reward (tr x) = v ∧
      ∀ y, v ≤ cost y - reward (tr y)) := by
  constructor
  · rintro ⟨hval, hmin⟩
    obtain ⟨x, hsub, hx⟩ := attain f
    have bound (y : C) : v ≤ cost y - reward (tr y) :=
      (hmin (tr y)).trans (sub_le_sub_right (lower y) _)
    have heq : tr x = f := by
      by_contra ne
      have hlt := strict (lt_of_le_of_ne hsub (Ne.symm ne))
      linarith [bound x]
    exact ⟨x, heq, by rw [heq, hx, hval], bound⟩
  · rintro ⟨x, rfl, hval, hmin⟩
    have bound (g : P) : v ≤ m g - reward g := by
      obtain ⟨y, hsub, hy⟩ := attain g
      calc
        v ≤ cost y - reward (tr y) := hmin y
        _ ≤ m g - reward g := sub_le_sub hy.le (strict.monotone hsub)
    exact ⟨le_antisymm (by linarith [lower x]) (bound (tr x)), bound⟩

#print axioms optimal

end CutTrace
