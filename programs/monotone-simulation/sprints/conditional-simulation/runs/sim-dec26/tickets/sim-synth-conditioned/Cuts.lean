import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Tauto

namespace Conditioned
open Finset

variable {α : Type} [DecidableEq α]

/-- At a binary split, labels in the left and right child and the rest
    of the trace are a, b and r respectively. -/
theorem exactCharge (a b r : Finset α) :
    let l := a ∩ (b ∪ r)
    let k := b ∩ (a ∪ r)
    let t := (a ∪ b) ∩ r
    ((a ∪ b) \ t).card =
      (a \ l).card + (b \ k).card + ((l ∪ k) \ t).card := by
  intro l k t
  have receipt : ((a ∪ b) \ t) = ((a \ l) ∪ (b \ k)) ∪ ((l ∪ k) \ t) := by
    ext
    simp only [l, k, t, mem_sdiff, mem_inter, mem_union]
    tauto
  have sep : Disjoint (a \ l) (b \ k) := by
    rw [disjoint_left]
    simp only [l, k, mem_sdiff, mem_inter, mem_union]
    intro x hx hy
    tauto
  have edge : Disjoint ((a \ l) ∪ (b \ k)) ((l ∪ k) \ t) := by
    rw [disjoint_left]
    simp only [l, k, t, mem_sdiff, mem_inter, mem_union]
    intro x hx hy
    tauto
  rw [receipt, card_union_of_disjoint edge, card_union_of_disjoint sep]

/-- Guessed label exemptions need no consistency test for soundness. -/
theorem upperCharge (a b l k t : Finset α) :
    ((a ∪ b) \ t).card ≤ (a \ l).card + (b \ k).card + ((l ∪ k) \ t).card := by
  have sub : ((a ∪ b) \ t) ⊆ ((a \ l) ∪ (b \ k)) ∪ ((l ∪ k) \ t) := by
    intro x hx
    simp only [mem_sdiff, mem_union] at hx ⊢
    tauto
  exact (card_le_card sub).trans ((card_union_le ..).trans
    (Nat.add_le_add_right (card_union_le ..) _))

/-- Only earlier borrowed gates can affect a gate. -/
def delivers (ok : ℕ → Prop) (out inp : Finset ℕ) : Prop :=
  ∀ g ∈ out, (∀ i ∈ inp, i < g → ok i) → ok g

theorem glue (ok : ℕ → Prop) (a b l k t u : Finset ℕ)
    (left : delivers ok a l) (right : delivers ok b k)
    (outputs : t ⊆ a ∪ b) (needs : (l ∪ k) \ (a ∪ b) ⊆ u) :
    delivers ok t u := by
  have both : delivers ok (a ∪ b) u := by
    intro g
    induction g using Nat.strong_induction_on with
    | h g ih =>
      intro hg ready
      have pay : ∀ i ∈ l ∪ k, i < g → ok i := by
        intro i hi earlier
        by_cases provided : i ∈ a ∪ b
        · exact ih i earlier provided (fun j hj hj' => ready j hj (lt_trans hj' earlier))
        · exact ready i (needs (mem_sdiff.mpr ⟨hi, provided⟩)) earlier
      rcases mem_union.mp hg with ga | gb
      · exact left g ga (fun i hi => pay i (mem_union_left _ hi))
      · exact right g gb (fun i hi => pay i (mem_union_right _ hi))
  exact fun g hg => both g (outputs hg)

#print axioms exactCharge
#print axioms upperCharge
#print axioms glue
end Conditioned
