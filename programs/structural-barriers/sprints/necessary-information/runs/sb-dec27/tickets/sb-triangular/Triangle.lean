import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fin.Tuple.Basic
import Mathlib.Order.Fin.Basic
import Mathlib.Data.Nat.Find
import Mathlib.Data.Finset.Card

/-! The order of the two lists in the progress inequality is essential. -/

namespace Triangular

open Finset
open scoped Classical

variable {X Z : Type}

def Has (P : X → Z → Prop) (F : X → Prop) (n : ℕ) : Prop :=
  ∃ (x : Fin n → X) (z : Fin n → Z),
    (∀ i, F (x i)) ∧ (∀ i, P (x i) (z i)) ∧ ∀ i j, i < j → ¬P (x i) (z j)

theorem extend {P : X → Z → Prop} {F G : X → Prop} {m n : ℕ}
    (sub : ∀ x, G x → F x) (old : Has P G m)
    (u : Fin n → X) (v : Fin n → Z) (inside : ∀ j, F (u j))
    (hits : ∀ j, P (u j) (v j)) (fresh : ∀ j k, j < k → ¬P (u j) (v k))
    (lost : ∀ x, G x → ∀ j, ¬P x (v j)) :
    Has P F (m + n) := by
  obtain ⟨x, z, inG, diag, above⟩ := old
  refine ⟨Fin.addCases (motive := fun _ => X) x u,
    Fin.addCases (motive := fun _ => Z) z v, ?_, ?_, ?_⟩
  · intro i
    cases i using Fin.addCases with
    | left i => simpa only [Fin.addCases_left] using sub _ (inG i)
    | right i => simpa only [Fin.addCases_right] using inside i
  · intro i
    cases i using Fin.addCases with
    | left i => simpa only [Fin.addCases_left] using diag i
    | right i => simpa only [Fin.addCases_right] using hits i
  · intro i j hij
    cases i using Fin.addCases <;> cases j using Fin.addCases <;>
      simp only [Fin.addCases_left, Fin.addCases_right]
    · exact above _ _ hij
    · exact lost _ (inG _) _
    · simp only [Fin.lt_def, Fin.coe_natAdd, Fin.coe_castAdd] at hij
      omega
    · exact fresh _ _ ((Fin.natAdd_lt_natAdd_iff _).mp hij)

variable [Fintype X]

noncomputable def rank (P : X → Z → Prop) (F : X → Prop) : ℕ :=
  Nat.findGreatest (Has P F) (Fintype.card X)

theorem attained (P : X → Z → Prop) (F : X → Prop) : Has P F (rank P F) := by
  apply Nat.findGreatest_spec (Nat.zero_le _)
  exact ⟨Fin.elim0, Fin.elim0, fun i => Fin.elim0 i, fun i => Fin.elim0 i, fun i => Fin.elim0 i⟩

theorem bounded {P : X → Z → Prop} {F : X → Prop} {n : ℕ} (h : Has P F n) :
    n ≤ rank P F := by
  apply Nat.le_findGreatest _ h
  obtain ⟨x, z, _, diag, above⟩ := h
  have inj : Function.Injective x := by
    intro i j eq
    rcases lt_trichotomy i j with h | h | h
    · exact (above i j h (eq.symm ▸ diag j)).elim
    · exact h
    · exact (above j i h (eq ▸ diag i)).elim
  simpa only [Fintype.card_fin] using Fintype.card_le_of_injective x inj

theorem progress {P : X → Z → Prop} {F G : X → Prop} {d : ℕ}
    (sub : ∀ x, G x → F x)
    (u : Fin d → X) (v : Fin d → Z) (inside : ∀ j, F (u j))
    (hits : ∀ j, P (u j) (v j)) (fresh : ∀ j k, j < k → ¬P (u j) (v k))
    (lost : ∀ x, G x → ∀ j, ¬P x (v j)) :
    rank P G + d ≤ rank P F :=
  bounded (extend sub (attained P G) u v inside hits fresh lost)

#print axioms progress

end Triangular
