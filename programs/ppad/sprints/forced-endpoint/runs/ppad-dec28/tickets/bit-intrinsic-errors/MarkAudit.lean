import Mathlib.Data.Finset.Prod
import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Card

/- A slot is the observable part of one physical gate's code up to sign.
   None covers terminals and all incomplete records. A complete word starts
   with no marks. A negation may retain a slot. One step adds at most one mark
   to a single existing word. No bound on the number of later uses. -/
namespace MarkAudit
variable {X V : Type} [DecidableEq V] {s : ℕ}

abbrev Slot (X V : Type) := Option (X × Finset V)

def score (z : Slot X V) : Option (X × ℕ) :=
  z.map fun p => (p.1, p.2.card)

def Allowed (g : Fin s → Slot X V) : Prop :=
  ∀ i x A, g i = some (x,A) → A = ∅ ∨
    ∃ j, j < i ∧ ∃ B, g j = some (x,B) ∧ (A = B ∨ ∃ v, A = insert v B)

theorem levels (g : Fin s → Slot X V) (h : Allowed g)
    (i : Fin s) (x : X) (A : Finset V) (doneAt : g i = some (x,A))
    (k : ℕ) (hk : k ≤ A.card) :
    ∃ j, score (g j) = some (x,k) := by
  by_cases e : k = A.card
  · exact ⟨i, by rw [doneAt, e]; rfl⟩
  rcases h i x A doneAt with empty | ⟨j, hj, B, hB, step⟩
  · simp [empty] at hk
    simp [empty, hk] at e
  have bound : A.card ≤ B.card + 1 := by
    rcases step with same | ⟨v, ins⟩
    · simp [same]
    · rw [ins]
      exact Finset.card_insert_le v B
  exact levels g h j x B hB k (by omega)
termination_by i.val

theorem charge [DecidableEq X] [Fintype V] (g : Fin s → Slot X V) (h : Allowed g)
    (errors : Finset X) (issued : ∀ x ∈ errors, ∃ i, g i = some (x,Finset.univ)) :
    errors.card * (Fintype.card V + 1) ≤ s := by
  let need := errors ×ˢ Finset.range (Fintype.card V + 1)
  have sub : need.image some ⊆ Finset.univ.image (fun i => score (g i)) := by
    intro z hz
    obtain ⟨⟨x,k⟩, pair, rfl⟩ := Finset.mem_image.mp hz
    obtain ⟨ex, lt⟩ := Finset.mem_product.mp pair
    obtain ⟨i, hi⟩ := issued x ex
    have le : k ≤ (Finset.univ : Finset V).card := by
      simpa [Nat.lt_succ_iff] using (Finset.mem_range.mp lt)
    obtain ⟨j,hj⟩ := levels g h i x _ hi k le
    exact Finset.mem_image.mpr ⟨j, Finset.mem_univ _, hj⟩
  have card := (Finset.card_le_card sub).trans Finset.card_image_le
  rw [Finset.card_image_of_injective _ (fun _ _ eq => Option.some.inj eq)] at card
  simpa [need] using card

#print axioms levels
#print axioms charge
end MarkAudit
