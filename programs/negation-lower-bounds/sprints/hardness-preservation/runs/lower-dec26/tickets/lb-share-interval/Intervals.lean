import Mathlib.Order.Basic

namespace PersistentSections

variable {α : Type*} [Preorder α]

/-- Two endpoint chains as in the rank comparison (30). The split
indexed by each sign has an ordinary and an enlarged version. -/
structure Pair (lo mid hi : Bool → α)
    (small large : Bool → α → Prop) (center : α → Prop) : Prop where
  lower : ∀ b, lo b ≤ mid b
  upper : ∀ b, mid b ≤ hi b
  start : ∀ b, small b (lo b)
  finish : ∀ b, ¬ center (hi b)
  enlarge : ∀ b x, small b x → large b x
  monoSmall : ∀ b ⦃x y⦄, x ≤ y → small b x → small b y
  monoLarge : ∀ b ⦃x y⦄, x ≤ y → large b x → large b y
  monoCenter : ∀ ⦃x y⦄, x ≤ y → center x → center y

variable {lo mid hi : Bool → α} {small large : Bool → α → Prop}
  {center : α → Prop}

/-- Either one entire upper interval rejects at both enlarged signs
or both lower intervals reject only on their own side. -/
theorem split (P : Pair lo mid hi small large center) :
    (∃ b, ∀ x, mid b ≤ x → x ≤ hi b →
      large b x ∧ large (!b) x ∧ ¬ center x) ∨
    (∀ b x, lo b ≤ x → x ≤ mid b →
      small b x ∧ ¬ large (!b) x ∧ ¬ center x) := by
  by_cases H : ∃ b, large (!b) (mid b)
  · obtain ⟨b, hb⟩ := H
    left
    refine ⟨b, ?_⟩
    intro x hx hy
    exact ⟨P.enlarge _ _ (P.monoSmall b ((P.lower b).trans hx) (P.start b)),
      P.monoLarge (!b) hx hb, fun hc => P.finish b (P.monoCenter hy hc)⟩
  · right
    intro b x hx hy
    exact ⟨P.monoSmall b hx (P.start b),
      fun hl => H ⟨b, P.monoLarge (!b) hy hl⟩,
      fun hc => P.finish b (P.monoCenter (hy.trans (P.upper b)) hc)⟩

/-- Cross-incomparability throughout the two lower intervals. -/
theorem opposite (P : Pair lo mid hi small large center)
    (x y : α) (fx : small false x) (gx : ¬ large true x)
    (fy : small true y) (gy : ¬ large false y) : ¬ x ≤ y ∧ ¬ y ≤ x :=
  ⟨fun h => gy (P.enlarge false y (P.monoSmall false h fx)),
   fun h => gx (P.enlarge true x (P.monoSmall true h fy))⟩

#print axioms split
#print axioms opposite

end PersistentSections
