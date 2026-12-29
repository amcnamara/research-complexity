import Mathlib.Data.Finset.Card

/-! The last step of an audit. On the protected set V every old evaluation
replays. Any old set of size below four survives, and four old members of a
larger set survive. A fresh triple crossing V has an outside winner. -/
namespace Audit

variable {α : Type} [DecidableEq α]
variable {old new V : Finset α} {w : α}
variable {win : Finset α → α} {r : Bool}

omit [DecidableEq α] in
theorem survives (proposal : w ∈ V)
    (same : ∀ u ∈ V, u ∈ old ↔ u ∈ new)
    (small : old.card ≤ 3 → old ⊆ new)
    (large : 4 ≤ old.card → 4 ≤ new.card)
    (member : r = true → w ∈ old)
    (tiny : old.card ≤ 2 → r = false)
    (exactOld : old.card = 3 → (r = true ↔ win old = w))
    (outside : new.card = 3 → ¬new ⊆ V → win new ∉ V) :
    (r = true → w ∈ new) ∧ (new.card ≤ 2 → r = false) ∧
    (new.card = 3 → (r = true ↔ win new = w)) := by
  refine ⟨fun bit => (same w proposal).mp (member bit), ?_, ?_⟩
  · intro bound
    apply tiny
    have few : old.card ≤ 3 := by
      by_contra! high
      have := large high
      omega
    exact (Finset.card_le_card (small few)).trans bound
  · intro triple
    have few : old.card ≤ 3 := by
      by_contra! high
      have := large high
      omega
    by_cases three : old.card = 3
    · have h : old = new :=
        Finset.eq_of_subset_of_card_le (small few) (by omega)
      rw [← h]
      exact exactOld three
    have cross : ¬new ⊆ V := by
      intro sub
      have opp : new ⊆ old := fun u hu => (same u (sub hu)).mpr hu
      have := Finset.card_le_card opp
      omega
    have diff : win new ≠ w := by
      intro h
      exact outside triple cross (h.symm ▸ proposal)
    simp [tiny (by omega), diff]

omit [DecidableEq α] in
theorem obstruction {A : Finset α} {f g : α → Bool} {z : α}
    (agree : ∀ w ∈ A, f w = g w)
    (fresh : z ∉ A)
    (genuine : ∃ w ∈ A, f w = true)
    (retains : ∀ w ∈ A, g w = true → z = w) : False := by
  obtain ⟨u, hu, pass⟩ := genuine
  have eq : z = u := retains u hu ((agree u hu).symm.trans pass)
  exact fresh (eq.symm ▸ hu)

#print axioms survives
#print axioms obstruction
end Audit
