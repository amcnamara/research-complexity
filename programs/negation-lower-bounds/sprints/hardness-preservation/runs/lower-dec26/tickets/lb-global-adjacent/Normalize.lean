import Mathlib.Data.Fintype.EquivFin

namespace Normalize
open Finset

/-- A prescribed injective correspondence of touched components can be
    completed if the remaining positions have the same cardinality. -/
theorem fill {V W : Type} [Fintype V] [Fintype W]
    (touched : Finset V) (occupied : Finset W)
    (balanced : Fintype.card V = Fintype.card W)
    (same : touched.card = occupied.card) :
    Nonempty ({i : V // i ∉ touched} ≃ {j : W // j ∉ occupied}) := by
  classical
  apply Fintype.card_eq.mp
  simp [Fintype.card_subtype_compl, balanced, same]

/-- Closing c paths, joining j pairs and keeping the others as paths
    consumes exactly the remaining source paths after a new prescribed
    join of two unused paths. -/
theorem reserve (m c j k : ℕ) (space : c+2*j ≤ m)
    (new : 1 ≤ j)
    (untouched : k ≤ m - (c+2*j)) :
    m - k - 2 = c + 2*(j-1) + (m - (c+2*j) - k) := by omega

/-- A positive restriction may substitute the same lower padding on
    both inputs even if the matched upper padding contains more ones. -/
theorem project {V W : Type} [Preorder V] [Preorder W]
    (F : V × W → Prop) (a b : W) (hb : a ≤ b)
    (L R : V → Prop)
    (pos : ∀ v, L v → F (v, a))
    (neg : ∀ v, R v → ¬ F (v, b))
    (mono : ∀ x y, x ≤ y → F x → F y) :
    (∀ v, L v → F (v, a)) ∧ (∀ v, R v → ¬F (v, a)) := by
  refine ⟨pos, ?_⟩
  intro v hv hp
  exact neg v hv (mono (v, a) (v, b) ⟨le_rfl, hb⟩ hp)

#print axioms fill
#print axioms reserve
#print axioms project
end Normalize
