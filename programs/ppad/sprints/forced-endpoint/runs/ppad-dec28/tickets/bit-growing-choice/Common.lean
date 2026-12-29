import Mathlib.Data.Fintype.Card
import Mathlib.Data.Finset.Card

/- A fixed stock of Boolean labels. Rows need not have the same answer count. -/
namespace GrowingChoice
open Finset
variable {R V Q : Type}

def can (E : R → V → Prop) (f : Q → V → Bool) (r : R) (q : Q) (b : Bool) : Prop :=
  ∃ v, E r v ∧ f q v = b

theorem shared (E : R → V → Prop) (f : Q → V → Bool)
    (pair : ∀ q i j, ∃ b, can E f i q b ∧ can E f j q b) :
    ∃ y : Q → Bool, ∀ q i, can E f i q (y q) := by
  classical
  suffices h : ∀ q, ∃ b, ∀ i, can E f i q b by
    exact ⟨fun q => Classical.choose (h q), fun q => Classical.choose_spec (h q)⟩
  intro q
  by_cases h : ∀ i, can E f i q false
  · exact ⟨false,h⟩
  · obtain ⟨i, hi⟩ := not_forall.mp h
    refine ⟨true, fun j => ?_⟩
    obtain ⟨b, bi, bj⟩ := pair q i j
    cases b
    · exact False.elim (hi bi)
    · exact bj

/-- The proposal union may include every branch of the side-bit tree. -/
theorem missed [Fintype R] (E : R → V → Prop)
    (disjoint : ∀ r s v, E r v → E s v → r = s)
    (G : Finset V) (small : G.card < Fintype.card R) :
    ∃ r, ∀ v ∈ G, ¬ E r v := by
  classical
  apply Classical.byContradiction
  intro n
  have select (r : R) : ∃ v, v ∈ G ∧ E r v := by
    apply Classical.byContradiction
    intro h
    exact n ⟨r, fun v hv e => h ⟨v,hv,e⟩⟩
  let z := fun r => Classical.choose (select r)
  have hit (r : R) : z r ∈ G ∧ E r (z r) := Classical.choose_spec (select r)
  have bound : (univ : Finset R).card ≤ G.card := by
    apply card_le_card_of_injOn z (fun r _ => (hit r).1)
    intro r _ s _ eq
    apply disjoint r s (z r) (hit r).2
    rw [eq]
    exact (hit s).2
  rw [card_univ] at bound
  exact (not_le_of_gt small) bound

theorem lower [Fintype R] (E : R → V → Prop) (f : Q → V → Bool)
    (pair : ∀ q i j, ∃ b, can E f i q b ∧ can E f j q b)
    (disjoint : ∀ r s v, E r v → E s v → r = s)
    (G : (Q → Bool) → Finset V)
    (small : ∀ y, (G y).card < Fintype.card R) :
    ∃ (y : Q → Bool) (r : R), (∀ q, can E f r q (y q)) ∧
      ∀ v ∈ G y, ¬ E r v := by
  obtain ⟨y, hy⟩ := shared E f pair
  obtain ⟨r, hr⟩ := missed E disjoint (G y) (small y)
  exact ⟨y,r,fun q => hy q r,hr⟩

#print axioms shared
#print axioms missed
#print axioms lower
end GrowingChoice
