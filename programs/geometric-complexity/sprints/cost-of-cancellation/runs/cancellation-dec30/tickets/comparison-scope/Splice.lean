import Mathlib.Data.Fintype.Card
import Mathlib.Data.Set.Basic

namespace GroupCuts

variable {I V : Type}
-- A member of R i j is the set of internal vertices of one direct path.
def Hits (R : I → I → Set (Set V)) (i j : I) (x : V) : Prop :=
  ∀ a ∈ R i j, x ∈ a

/-- If arbitrary pairs of paths can be spliced and simplified, a common
vertex on all cross paths hits an entire original path family. -/
theorem split (R : I → I → Set (Set V)) {i j r l : I} {q : V}
    (cross : ∀ a ∈ R i j, ∀ b ∈ R r l, ∃ c ∈ R i l, c ⊆ a ∪ b)
    (hq : Hits R i l q) : Hits R i j q ∨ Hits R r l q := by
  by_cases h : Hits R i j q
  · exact .inl h
  · right
    intro b hb
    by_contra miss
    apply h
    intro a ha
    obtain ⟨c, hc, sub⟩ := cross a ha b hb
    exact (Set.mem_union _ _ _ |>.mp (sub (hq c hc))).resolve_right miss

/-- The ambient vertices V here are just the nonterminals. The indices I
are the active groups. The cost arguments and the diagonal obstruction
supply forced, row, col and diagonal. The splice premise is on path sets. -/
theorem count [Fintype V] (R : I → I → Set (Set V))
    (E : Type) [Fintype E] (src dst : E → I)
    (distinct : ∀ e f, src e = src f → dst e = dst f → e = f)
    (paths : ∀ e, (R (src e) (dst e)).Nonempty)
    (forced : ∀ i j, (R i j).Nonempty → ∃ x, Hits R i j x)
    (row : ∀ i j l x, (R i j).Nonempty → (R i l).Nonempty →
      Hits R i j x → Hits R i l x → j = l)
    (col : ∀ i r j x, (R i j).Nonempty → (R r j).Nonempty →
      Hits R i j x → Hits R r j x → i = r)
    (diagonal : ∀ i j r x, Hits R i j x → Hits R r i x →
      (R i j).Nonempty → (R r i).Nonempty → False)
    (splice : ∀ i j r l x, i ≠ l → Hits R i j x → Hits R r l x →
      ∀ a ∈ R i j, ∀ b ∈ R r l, ∃ c ∈ R i l, c ⊆ a ∪ b) :
    Fintype.card E ≤ Fintype.card V := by
  let g (e : E) := Classical.choose (forced _ _ (paths e))
  have hit (e : E) : Hits R (src e) (dst e) (g e) :=
    Classical.choose_spec (forced _ _ (paths e))
  apply Fintype.card_le_of_injective g
  intro e f heq
  have h₁ := hit e
  have h₂ := hit f
  rw [← heq] at h₂
  have unequal : src e ≠ dst f := by
    intro h
    rw [← h] at h₂
    exact diagonal _ _ _ _ h₁ h₂ (paths e) (by rw [h]; exact paths f)
  have cross := splice _ _ _ _ _ unequal h₁ h₂
  obtain ⟨a, ha⟩ := paths e
  obtain ⟨b, hb⟩ := paths f
  obtain ⟨c, hc, _⟩ := cross a ha b hb
  have hc' : (R (src e) (dst f)).Nonempty := ⟨c, hc⟩
  obtain ⟨q, hq⟩ := forced _ _ hc'
  rcases split R cross hq with left | right
  · have hd := row _ _ _ _ (paths e) hc' left hq
    have hs := col _ _ _ _ hc' (paths f) (by rw [← hd]; exact h₁) h₂
    exact distinct e f hs hd
  · have hs := col _ _ _ _ hc' (paths f) hq right
    have hd := row _ _ _ _ (paths e) hc' h₁ (by rw [hs]; exact h₂)
    exact distinct e f hs hd

#print axioms split
#print axioms count

end GroupCuts
