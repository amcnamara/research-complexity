import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Union
import Mathlib.Tactic.Linarith

/- A minimizer for a region R suffices for every smaller sample X,
   even with an additional increasing subspace cost. -/
namespace SampleRegion

variable {Q C : Type} [DecidableEq Q] [DecidableEq C]
variable (S : Q → Finset C) (u : ℤ)

def cells (X : Finset C) (B : Finset Q) := X ∪ B.biUnion S
def cost (X : Finset C) (B : Finset Q) : ℤ := (cells S X B).card - u * B.card

theorem cross {X R : Finset C} (hx : X ⊆ R) (A B : Finset Q) :
    cost S u R (A ∪ B) + cost S u X (A ∩ B) ≤ cost S u R A + cost S u X B := by
  have hu : cells S R (A ∪ B) ⊆ cells S R A ∪ cells S X B := by
    intro x h
    simp only [cells, Finset.mem_union, Finset.mem_biUnion] at *
    rcases h with hr | ⟨a, ha | ha, hs⟩
    · exact .inl (.inl hr)
    · exact .inl (.inr ⟨a, ha, hs⟩)
    · exact .inr (.inr ⟨a, ha, hs⟩)
  have hi : cells S X (A ∩ B) ⊆ cells S R A ∩ cells S X B := by
    intro x h
    simp only [cells, Finset.mem_union, Finset.mem_inter, Finset.mem_biUnion] at *
    rcases h with h | ⟨a, ⟨ha,hb⟩, hs⟩
    · exact ⟨.inl (hx h), .inl h⟩
    · exact ⟨.inr ⟨a, ha, hs⟩, .inr ⟨a, hb, hs⟩⟩
  have key := Nat.add_le_add (Finset.card_le_card hu) (Finset.card_le_card hi)
  rw [Finset.card_union_add_card_inter] at key
  have eq : u * ((A ∪ B).card : ℤ) + u * ((A ∩ B).card : ℤ) =
      u * (A.card : ℤ) + u * (B.card : ℤ) := by
    rw [← mul_add, ← mul_add]
    exact congrArg (u * ·) (by exact_mod_cast Finset.card_union_add_card_inter A B)
  unfold cost
  linarith

theorem restrict_min {X R : Finset C} (hx : X ⊆ R) {A B : Finset Q}
    {m k : ℕ} (cap : A.card + k ≤ m) (small : B.card ≤ k)
    (opt : ∀ J : Finset Q, J.card ≤ m → cost S u R A ≤ cost S u R J)
    (g : Finset Q → ℤ) (mono : Monotone g) :
    ∃ J ⊆ A, J.card ≤ k ∧ cost S u X J + g J ≤ cost S u X B + g B := by
  have h := opt (A ∪ B) ((Finset.card_union_le A B).trans
    ((Nat.add_le_add_left small _).trans cap))
  have sub : A ∩ B ⊆ B := Finset.inter_subset_right
  refine ⟨A ∩ B, Finset.inter_subset_left, (Finset.card_le_card sub).trans small, ?_⟩
  linarith [cross S u hx A B, mono sub]

#print axioms cross
#print axioms restrict_min
end SampleRegion
