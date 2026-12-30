import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Card

namespace DownsetTest

/-- A height-h prefix after the flip that sends height z to zero. -/
def onBit (z h j : ℕ) : Prop :=
  (z ≤ j ∧ j < h) ∨ (h ≤ j ∧ j < z)

/-- Every singleton below the row must still be a projected row.
    Indices beyond the block length are padded by zeros. -/
def Singletons (z h : ℕ) : Prop :=
  ∀ j, onBit z h j → ∃ u, ∀ i, onBit z u i ↔ i = j

theorem near (z h : ℕ) (ok : Singletons z h) : h ≤ z+1 ∧ z ≤ h+1 := by
  constructor
  · by_contra bad
    obtain ⟨u, hu⟩ := ok (z+1) (by unfold onBit; omega)
    have a := (hu (z+1)).mpr rfl
    have b := (hu z).mp
    unfold onBit at a b
    omega
  · by_contra bad
    obtain ⟨u, hu⟩ := ok h (by unfold onBit; omega)
    have a := (hu h).mpr rfl
    have b := (hu (h+1)).mp
    unfold onBit at a b
    omega

/-- The domain is a family of distinct projected words. Its height tuples
    are injective. Singleton closure is only used inside each block. -/
theorem capacity {r : ℕ} {D : Type} [Fintype D]
    (z : Fin r → ℕ) (height : D → Fin r → ℕ)
    (inj : Function.Injective height) (ok : ∀ w i, Singletons (z i) (height w i)) :
    Fintype.card D ≤ 3^r := by
  let code (w : D) (i : Fin r) : Fin 3 :=
    ⟨height w i + 1 - z i, by have := near _ _ (ok w i); omega⟩
  have hi : Function.Injective code := by
    intro x y h
    apply inj
    funext i
    have he : height x i + 1 - z i = height y i + 1 - z i :=
      congrArg Fin.val (congrFun h i)
    have hx := near _ _ (ok x i)
    have hy := near _ _ (ok y i)
    omega
  simpa [Fintype.card_fun] using Fintype.card_le_of_injective code hi

#print axioms near
#print axioms capacity

end DownsetTest
