import Mathlib.Data.Finset.Card

/- Completion of short supports without forcing a positive classifier
   to contain either of the layer thresholds. -/
namespace ActiveUnions

open Finset

variable {α β : Type} {k : ℕ}
variable {K T : Finset α → Finset β → Prop}

def HasPair (k : ℕ) (K : Finset α → Finset β → Prop)
    (X : Finset α) (Y : Finset β) : Prop :=
  ∃ p ⊆ X, ∃ q ⊆ Y, p.card = k ∧ q.card = k ∧ K p q

def HasShort (k : ℕ) (T : Finset α → Finset β → Prop)
    (X : Finset α) (Y : Finset β) : Prop :=
  ∃ u ⊆ X, ∃ v ⊆ Y, u.card ≤ k ∧ v.card ≤ k ∧ T u v

theorem completeShort
    (up : ∀ u v p q, u ⊆ p → v ⊆ q → T u v → T p q)
    (hit : ∀ (p : Finset α) (q : Finset β), p.card = k → q.card = k → T p q → K p q)
    {X : Finset α} {Y : Finset β} (x : k ≤ X.card) (y : k ≤ Y.card)
    (h : HasShort k T X Y) : HasPair k K X Y := by
  obtain ⟨u, hu, v, hv, su, sv, accept⟩ := h
  obtain ⟨p, up', px, cp⟩ := exists_subsuperset_card_eq hu su x
  obtain ⟨q, vq, qy, cq⟩ := exists_subsuperset_card_eq hv sv y
  exact ⟨p, px, q, qy, cp, cq, hit p q cp cq (up u v p q up' vq accept)⟩

theorem shortIff
    (up : ∀ u v p q, u ⊆ p → v ⊆ q → T u v → T p q)
    (agrees : ∀ (p : Finset α) (q : Finset β), p.card = k → q.card = k → (T p q ↔ K p q))
    (X : Finset α) (Y : Finset β) :
    HasPair k K X Y ↔ k ≤ X.card ∧ k ≤ Y.card ∧ HasShort k T X Y := by
  constructor
  · rintro ⟨p, hp, q, hq, cp, cq, accepted⟩
    exact ⟨cp ▸ card_le_card hp, cq ▸ card_le_card hq,
      p, hp, q, hq, cp.le, cq.le, (agrees p q cp cq).mpr accepted⟩
  · rintro ⟨x, y, h⟩
    exact completeShort up (fun p q cp cq => (agrees p q cp cq).mp) x y h

/-- Charging only the total could permit k+1 labels on one side. -/
theorem totalCounter (k : ℕ) (pos : 0 < k) (X : Finset α) (Y : Finset β)
    (hx : X.card = k + 1) (_hy : Y.card = k) :
    let S : Finset α → Finset β → Prop := fun p _ => k < p.card
    (∀ (p : Finset α) (q : Finset β), p.card = k → q.card = k → ¬ S p q) ∧
    (∃ u ⊆ X, ∃ v ⊆ Y, u.card + v.card ≤ k + k ∧ S u v) ∧
    ¬HasPair k S X Y := by
  dsimp
  have no : ∀ p : Finset α, p.card = k → ¬ k < p.card := by intros; omega
  refine ⟨fun p _ h _ => no p h, ?_, ?_⟩
  · refine ⟨X, Subset.rfl, ∅, empty_subset _, ?_, ?_⟩
    · simp only [card_empty]; omega
    · omega
  · rintro ⟨p, _, _, _, e, _, gt⟩
    exact no p e gt

end ActiveUnions
#print axioms ActiveUnions.completeShort
#print axioms ActiveUnions.shortIff
#print axioms ActiveUnions.totalCounter
