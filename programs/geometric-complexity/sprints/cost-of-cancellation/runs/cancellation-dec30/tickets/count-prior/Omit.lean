import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Powerset
import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Fintype.Pi
import Mathlib.Algebra.BigOperators.Fin

/-! Count records after erasing the choices at a distinguished subset of ties.
    The geometric argument supplying the subset and recovery is separate. -/

namespace Omit

open Finset

variable (I : Type) [Fintype I] [DecidableEq I] (D : ℕ)

abbrev Code :=
  Σ j : Fin (D + 1), Σ J : ↥(powersetCard j.val (univ : Finset I)), ↥(J.valᶜ) → Bool

theorem code_card :
    Fintype.card (Code I D) =
      ∑ j ∈ range (D + 1), (Fintype.card I).choose j * 2 ^ (Fintype.card I - j) := by
  rw [← Fin.sum_univ_eq_sum_range
    (fun j => (Fintype.card I).choose j * 2 ^ (Fintype.card I - j))]
  unfold Code
  rw [Fintype.card_sigma]
  refine Fintype.sum_congr _ _ fun j => ?_
  rw [Fintype.card_sigma]
  trans ∑ _J : ↥(powersetCard j.val (univ : Finset I)), 2 ^ (Fintype.card I - j.val)
  · refine Fintype.sum_congr _ _ fun J => ?_
    rw [Fintype.card_fun, Fintype.card_bool, Fintype.card_coe, card_compl,
      (mem_powersetCard.mp J.property).2]
  · rw [sum_const, card_univ, Fintype.card_coe, card_powersetCard, card_univ, smul_eq_mul]

variable {I D}

def restore (c : Code I D) (i : I) : Bool :=
  if hi : i ∈ c.2.1.valᶜ then c.2.2 ⟨i, hi⟩ else false

/-- A choice is false on every marked tie. The marked indices together with
    the full choices determine the object being counted. -/
theorem bound {X : Type} [Fintype X] (marked : X → Finset I) (choice : X → I → Bool)
    (small : ∀ x, (marked x).card ≤ D)
    (tie : ∀ x i, i ∈ marked x → choice x i = false)
    (determines : ∀ x y, marked x = marked y → choice x = choice y → x = y) :
    Fintype.card X ≤
      ∑ j ∈ range (D + 1), (Fintype.card I).choose j * 2 ^ (Fintype.card I - j) := by
  let code : X → Code I D := fun x =>
    ⟨⟨(marked x).card, Nat.lt_succ_of_le (small x)⟩,
      ⟨marked x, mem_powersetCard.mpr ⟨subset_univ _, rfl⟩⟩, fun i => choice x i.val⟩
  have recover (x : X) : restore (code x) = choice x := by
    funext i
    by_cases h : i ∈ marked x
    · simp [restore, code, h, tie x i h]
    · simp [restore, code, h]
  rw [← code_card I D]
  apply Fintype.card_le_of_injective code
  intro x y h
  refine determines x y (congrArg (fun c : Code I D => c.2.1.val) h) ?_
  rw [← recover x, ← recover y, h]

#print axioms code_card
#print axioms bound

end Omit
