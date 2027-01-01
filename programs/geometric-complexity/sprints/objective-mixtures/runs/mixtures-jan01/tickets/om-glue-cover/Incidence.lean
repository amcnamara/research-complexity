import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace MixtureIncidence

open Module

variable {K V : Type*} [Field K] [AddCommGroup V] [Module K V] [FiniteDimensional K V]

/-- A whole precursor face has a normal space inside that of any
    completion. Loss outside a coordinate space can only decrease. -/
theorem outside_mono {X Y : Submodule K V} (hxy : X ≤ Y) (T : Submodule K V) :
    finrank K X + finrank K (Y ⊓ T : Submodule K V) ≤
    finrank K Y + finrank K (X ⊓ T : Submodule K V) := by
  have h := Submodule.finrank_mono
    (show X ⊔ T ≤ Y ⊔ T from sup_le_sup_right hxy T)
  have hx := Submodule.finrank_sup_add_finrank_inf_eq X T
  have hy := Submodule.finrank_sup_add_finrank_inf_eq Y T
  omega

/-- Three different ways to make an earlier distribution tight. -/
theorem three_covers (X A B C : Submodule K V) (a b c : ℕ)
    (ha : finrank K X ≤ finrank K (X ⊓ A : Submodule K V) + a)
    (hb : finrank K X ≤ finrank K (X ⊓ B : Submodule K V) + b)
    (hc : finrank K X ≤ finrank K (X ⊓ C : Submodule K V) + c) :
    finrank K X ≤ finrank K (A ⊓ B ⊓ C : Submodule K V) + a + b + c := by
  have h₁ := outside_mono (show X ⊓ A ≤ X from inf_le_left) B
  have h₂ := outside_mono (show X ⊓ A ⊓ B ≤ X from inf_le_left.trans inf_le_left) C
  have h₃ := Submodule.finrank_mono (show X ⊓ A ⊓ B ⊓ C ≤ A ⊓ B ⊓ C from
    inf_le_inf_right C (inf_le_inf_right B inf_le_right))
  omega

/-- New projected codimension is the compulsory merger rank plus the
    change in deficit. Intersection with the coordinate space witnesses
    all but p compulsory directions. -/
theorem deficit (rankBefore rankAfter dimBefore dimAfter hit p : ℕ)
    (hr : rankAfter ≤ rankBefore) (hd : dimAfter ≤ dimBefore)
    (h₀ : dimBefore ≤ rankBefore) (h₁ : dimAfter ≤ rankAfter)
    (h₂ : hit ≤ dimBefore - dimAfter)
    (h₃ : rankBefore - rankAfter ≤ hit + p) :
    rankBefore - dimBefore ≤ rankAfter - dimAfter + p ∧
    (dimBefore - dimAfter) + (rankBefore - dimBefore) =
      (rankBefore - rankAfter) + (rankAfter - dimAfter) := by
  omega

/-- The second term pays both lost inequalities and loss in log incidence.
    Keep the signed contribution from old missing dimensions. -/
theorem charges (change price budget : ℝ) (hd : -17 * budget ≤ change)
    (hp : 0 ≤ price) (h : change + price ≤ 8 * budget) :
    change ≤ 8 * budget ∧ price ≤ 25 * budget ∧ change + 17 * budget ≤ 25 * budget :=
  ⟨by linarith, by linarith, by linarith⟩

#print axioms outside_mono
#print axioms three_covers
#print axioms deficit
#print axioms charges

end MixtureIncidence
