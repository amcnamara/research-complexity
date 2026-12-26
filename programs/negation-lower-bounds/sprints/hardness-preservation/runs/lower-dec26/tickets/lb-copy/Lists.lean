import Std

/- Deterministic extension in (17), after removing the common base.
   An occurrence has a list of singleton variables. Every active position
   that is already served by a long term or empty term can be dropped.
   The untouched active positions in J read from 'inside'. The remaining
   active positions outside J read from 'outside', with repeats allowed. -/
namespace CopyLists

variable {α : Type}

def hits (P : α → Prop) (row : List α) : Prop :=
  ∃ x ∈ row, P x

theorem chooseOutside (Y : α → Prop) (rows : List (List α))
    (active : ∀ row ∈ rows, hits Y row) :
    ∃ pay : List α, pay.length = rows.length ∧ (∀ x ∈ pay, Y x) ∧
      ∀ row ∈ rows, hits (fun x => x ∈ pay) row := by
  induction rows with
  | nil => exact ⟨[], rfl, by simp, by simp⟩
  | cons r rows ih =>
    obtain ⟨a, ha, ya⟩ := active r (by simp)
    obtain ⟨p, hp, yp, cover⟩ := ih (fun row hr => active row (by simp [hr]))
    refine ⟨a :: p, by simp [hp], ?_, ?_⟩
    · intro x hx
      rcases List.mem_cons.mp hx with h | h
      · exact h.symm ▸ ya
      · exact yp x h
    · intro row hr
      rcases List.mem_cons.mp hr with h | h
      · subst row
        exact ⟨a, ha, by simp⟩
      · obtain ⟨b, hb, pb⟩ := cover row h
        exact ⟨b, hb, by simp [pb]⟩

/-- 'unpaid' enumerates the union of singleton rows in the fixed group
    missed by the first mask. Only the covering direction is necessary.
    'large' lists the variables of all active long terms, with repetitions. -/
theorem extend (Y P : α → Prop) [DecidablePred Y]
    (inside outside : List (List α)) (unpaid large : List α)
    (within : ∀ x ∈ large, Y x)
    (active : ∀ row ∈ inside ++ outside, hits Y row)
    (left : ∀ row ∈ inside, ¬ hits P row → ∀ x ∈ row, x ∈ unpaid) :
    ∃ witness : List α,
      witness.length ≤ large.length + (unpaid.filter (fun a => decide (Y a))).length +
        outside.length ∧
      (∀ x ∈ witness, Y x) ∧ (∀ x ∈ large, x ∈ witness) ∧
      ∀ row ∈ inside ++ outside, hits (fun x => P x ∨ x ∈ witness) row := by
  obtain ⟨pay, count, subset, covered⟩ :=
    chooseOutside Y outside (fun row h => active row (by simp [h]))
  let needed := unpaid.filter (fun a => decide (Y a))
  refine ⟨large ++ needed ++ pay, ?_, ?_, ?_, ?_⟩
  · simp [count, needed, Nat.add_assoc]
  · intro x hx
    simp only [List.mem_append] at hx
    rcases hx with (h | h) | h
    · exact within x h
    · exact of_decide_eq_true (List.mem_filter.mp h).2
    · exact subset x h
  · intro x hx
    simp [hx]
  · intro row hr
    have h := active row hr
    rcases List.mem_append.mp hr with hi | ho
    · by_cases ok : hits P row
      · obtain ⟨a, ha, mn⟩ := ok
        exact ⟨a, ha, Or.inl mn⟩
      · obtain ⟨a, ha, ya⟩ := h
        have hn : a ∈ needed := List.mem_filter.mpr
          ⟨left row hi ok a ha, decide_eq_true ya⟩
        exact ⟨a, ha, Or.inr (by simp [hn])⟩
    · obtain ⟨a, ha, pa⟩ := covered row ho
      exact ⟨a, ha, Or.inr (by simp [pa])⟩

#print axioms extend
end CopyLists
