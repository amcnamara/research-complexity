import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Lattice.Basic
import Mathlib.Data.Fintype.Card

/-! In one group the unchanged set is empty or one entry on each side.
Assuming the non-input wires are constant, only the tapped raw bits
can distinguish these configurations. -/
namespace WeightCharge
open Finset
variable {X : Type} [Fintype X] [DecidableEq X]

def allowed (s : X → Bool) (U : Finset X) : Prop :=
  U = ∅ ∨ ∃ i j, s i ≠ s j ∧ U = {i, j}

theorem raw_taps (s : X → Bool) (D : Finset X)
    (partner : ∀ i, ∃ j, s i ≠ s j)
    (inj : ∀ U V, allowed s U → allowed s V →
      (∀ z ∈ D, z ∈ U ↔ z ∈ V) → U = V) :
    Fintype.card X ≤ D.card + 1 := by
  have unique (x y : X) (hx : x ∉ D) (hy : y ∉ D) : x = y := by
    by_cases e : s x = s y
    · obtain ⟨a, ha⟩ := partner x
      have xa : x ≠ a := fun h => ha (congrArg s h)
      have hya : s y ≠ s a := e ▸ ha
      have eq : ({x, a} : Finset X) = {y, a} := by
        apply inj _ _ (.inr ⟨x, a, ha, rfl⟩) (.inr ⟨y, a, hya, rfl⟩)
        intro z hz
        have zx : z ≠ x := fun h => hx (h ▸ hz)
        have zy : z ≠ y := fun h => hy (h ▸ hz)
        simp [zx, zy]
      have mem : x ∈ ({y, a} : Finset X) := eq ▸ (show x ∈ ({x, a} : Finset X) by simp)
      simpa [xa] using mem
    · have eq : ({x, y} : Finset X) = ∅ := by
        apply inj _ _ (.inr ⟨x, y, e, rfl⟩) (.inl rfl)
        intro z hz
        have zx : z ≠ x := fun h => hx (h ▸ hz)
        have zy : z ≠ y := fun h => hy (h ▸ hz)
        simp [zx, zy]
      simp at eq
  have small : (univ \ D).card ≤ 1 :=
    card_le_one.mpr (fun x hx y hy => unique x y (mem_sdiff.mp hx).2 (mem_sdiff.mp hy).2)
  rw [card_sdiff (subset_univ D), card_univ] at small
  omega

#print axioms raw_taps
end WeightCharge
