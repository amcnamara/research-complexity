import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.Powerset
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Order

namespace MixedClock
open Finset

variable {X S : Type} {L : ℕ}

def mistakes (bits pred : X → Fin L → Bool) (x : X) :=
  univ.filter (fun j => bits x j ≠ pred x j)

/-- A prediction can depend on the common transcript and all earlier
    true bits. No joint correctness of different requested cuts is needed. -/
theorem recover (bits pred : X → Fin L → Bool) (state : X → S)
    (prefixRule : ∀ x y i, state x = state y →
      (∀ j < i, bits x j = bits y j) → pred x i = pred y i)
    {x y : X} (same : state x = state y)
    (errs : mistakes bits pred x = mistakes bits pred y) :
    bits x = bits y := by
  funext i
  induction i using WellFoundedLT.induction with
  | ind i ih =>
    have flag : i ∈ mistakes bits pred x ↔ i ∈ mistakes bits pred y := by rw [errs]
    have e := prefixRule x y i same ih
    simp only [mistakes,mem_filter,mem_univ,true_and,e] at flag
    cases a : bits x i <;> cases b : bits y i <;>
      cases c : pred y i <;> simp_all

/-- Bound on the number of possible distinct binary strings, allowing
    multiple hidden layouts with the same string. -/
theorem count [Nonempty X] [Fintype S] [DecidableEq S] (bits pred : X → Fin L → Bool)
    (state : X → S) (cases : Finset X) (B : ℕ)
    (prefixRule : ∀ x y i, state x = state y →
      (∀ j < i, bits x j = bits y j) → pred x i = pred y i)
    (few : ∀ x ∈ cases, (mistakes bits pred x).card ≤ B) :
    (cases.image bits).card ≤ Fintype.card S *
      ((univ : Finset (Finset (Fin L))).filter (fun t => t.card ≤ B)).card := by
  let code : X → S × Finset (Fin L) := fun x => (state x,mistakes bits pred x)
  let book : Finset (S × Finset (Fin L)) :=
    univ ×ˢ (univ.filter (fun t => t.card ≤ B))
  have sub : cases.image code ⊆ book := by
    intro c hc
    obtain ⟨x,hx,rfl⟩ := mem_image.mp hc
    simp [book,code,few _ hx]
  have le : (cases.image bits).card ≤ (cases.image code).card := by
    classical
    have lift : ∀ b ∈ cases.image bits, ∃ x ∈ cases, bits x = b :=
      fun b hb => mem_image.mp hb
    choose! src hs he using lift
    apply card_le_card_of_injOn (fun b => code (src b))
    · intro b hb
      exact mem_image_of_mem _ (hs b hb)
    intro a ha b hb e
    calc
      a = bits (src a) := (he a ha).symm
      _ = bits (src b) := recover bits pred state prefixRule (congrArg Prod.fst e)
          (congrArg Prod.snd e)
      _ = b := he b hb
  have h := le.trans (card_le_card sub)
  simpa [book,card_product] using h

#print axioms recover
#print axioms count
end MixedClock
