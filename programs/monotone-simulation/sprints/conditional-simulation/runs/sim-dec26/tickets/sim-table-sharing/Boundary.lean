import Std

/-!
Local consistency and projection under an AND of independently chosen proofs.
Only the two proof supports, their possible literals and the requested boundary
are needed. They may overlap, including when both inputs use the same table.
-/
namespace Boundary

variable {L : Type} (opp : L → L)

def join (S T : L → Prop) (l : L) := S l ∨ T l
def mark (S B : L → Prop) (l : L) := S l ∧ B l
def clean (S : L → Prop) := ∀ l, S l → ¬S (opp l)
def below (D E B : L → Prop) (l : L) := D l ∧ (B l ∨ E (opp l))

theorem compatible (inv : ∀ l, opp (opp l) = l)
    (S T D E B : L → Prop)
    (left : ∀ l, S l → D l) (right : ∀ l, T l → E l)
    (a : clean opp S) (b : clean opp T) :
    clean opp (join S T) ↔
      ∀ l, mark S (below opp D E B) l → ¬mark T (below opp E D B) (opp l) := by
  constructor
  · intro ok l hs ht
    exact ok l (Or.inl hs.1) (Or.inr ht.1)
  · intro test
    have conflict (l : L) (hs : S l) (ht : T (opp l)) : False :=
      test l ⟨hs, left l hs, Or.inr (right _ ht)⟩
        ⟨ht, right _ ht, Or.inr (by rw [inv]; exact left l hs)⟩
    intro l h k
    rcases h with s | t <;> rcases k with u | v
    · exact a l s u
    · exact conflict l s v
    · exact conflict (opp l) u (by rw [inv]; exact t)
    · exact b l t v

theorem project (S T D E B : L → Prop)
    (left : ∀ l, S l → D l) (right : ∀ l, T l → E l) (l : L) :
    mark (join S T) B l ↔
    mark (join (mark S (below opp D E B)) (mark T (below opp E D B))) B l := by
  constructor
  · rintro ⟨s | t, h⟩
    · exact ⟨Or.inl ⟨s, left _ s, Or.inl h⟩, h⟩
    · exact ⟨Or.inr ⟨t, right _ t, Or.inl h⟩, h⟩
  · rintro ⟨s | t, h⟩
    · exact ⟨Or.inl s.1, h⟩
    · exact ⟨Or.inr t.1, h⟩

/-- The OR reply for each diagonal probe needs a distinct physical signal,
even if several different names or different copies refer to that signal. -/
theorem replies {I Wire : Type} (read : I → Wire → Prop) (live : Wire → I → Prop)
    (answer : ∀ i j, (∃ w, read i w ∧ live w j) ↔ i = j) :
    ∃ f : I → Wire, (∀ i, read i (f i) ∧ live (f i) i) ∧
      ∀ i j, f i = f j → i = j := by
  have has (i : I) := (answer i i).mpr rfl
  let f (i : I) := Classical.choose (has i)
  have ok (i : I) : read i (f i) ∧ live (f i) i := Classical.choose_spec (has i)
  refine ⟨f, ok, ?_⟩
  intro i j e
  exact (answer i j).mp ⟨f i, (ok i).1, by rw [e]; exact (ok j).2⟩

#print axioms compatible
#print axioms project
#print axioms replies

end Boundary
