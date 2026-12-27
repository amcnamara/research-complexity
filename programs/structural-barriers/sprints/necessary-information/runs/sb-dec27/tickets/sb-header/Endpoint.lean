import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Option
import Mathlib.Data.Fintype.BigOperators

/-! Unit vectors and one missing symbol force the first map to be injective.
    The reader may even see the first message here. -/

namespace Header

variable {I U M L : Type} [Fintype I] [Fintype L]

theorem exactForcesInjective
    (A : (U → I) → M) (B : M → U → Option I → L) (D : M → L → U → I → Prop)
    (exactOn : ∀ x u h i, x u ≠ i →
      (D (A x) (B (A x) u h) u i ↔ h = some i))
    (capacity : Fintype.card L ≤ Fintype.card I) : Function.Injective A := by
  intro x w he
  funext u
  by_contra diff
  have allBits : ∀ h i, D (A x) (B (A x) u h) u i ↔ h = some i := by
    intro h i
    by_cases hxi : x u = i
    · have hwi : w u ≠ i := fun eq => diff (hxi.trans eq.symm)
      rw [he]
      exact exactOn w u h i hwi
    · exact exactOn x u h i hxi
  have inj : Function.Injective (B (A x) u) := by
    intro h k eq
    have same (i : I) : h = some i ↔ k = some i := by
      rw [← allBits h i, ← allBits k i, eq]
    cases h with
    | none =>
      cases k with
      | none => rfl
      | some i => exact (same i).mpr rfl
    | some i => exact ((same i).mp rfl).symm
  have bad := Fintype.card_le_of_injective _ inj
  rw [Fintype.card_option] at bad
  omega

theorem exactFirstSize [Fintype U] [Fintype M]
    (A : (U → I) → M) (B : M → U → Option I → L) (D : M → L → U → I → Prop)
    (exactOn : ∀ x u h i, x u ≠ i →
      (D (A x) (B (A x) u h) u i ↔ h = some i))
    (capacity : Fintype.card L ≤ Fintype.card I) :
    Fintype.card I ^ Fintype.card U ≤ Fintype.card M := by
  classical
  have inj := exactForcesInjective A B D exactOn capacity
  simpa only [Fintype.card_fun] using Fintype.card_le_of_injective A inj

#print axioms exactForcesInjective
#print axioms exactFirstSize

end Header
