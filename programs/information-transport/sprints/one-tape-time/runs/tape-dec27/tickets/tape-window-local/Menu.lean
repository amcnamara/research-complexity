import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace LocalWindow
open Finset

variable {Word Start Record : Type}

/-- For each vector the successful starts can differ. For each start
"mix" uses the positions specified by the vector of the first word.
The rare-event hypothesis is the balanced projection count. -/
theorem simultaneous (words : Finset Word) (starts : Finset Start)
    (record : Word → Record) [DecidableEq Record]
    (ok : Record → Start → Prop) (mix : Start → Word → Word → Word)
    [DecidableEq Word] (p : ℕ)
    (rare : ∀ x ∈ words, ∀ i ∈ starts, ok (record x) i →
      (words.filter (fun y => mix i x y = x ∨ mix i x y = y)).card ≤ p)
    (large : (words.image record).card * (starts.card * p + 1) < words.card) :
    ∃ x ∈ words, ∃ y ∈ words, x ≠ y ∧ record x = record y ∧
      ∀ i ∈ starts, ok (record x) i → mix i x y ≠ x ∧ mix i x y ≠ y := by
  classical
  let row (a : Record) := words.filter (fun x => record x = a)
  have big : ∃ a ∈ words.image record, starts.card * p + 1 < (row a).card := by
    apply Classical.byContradiction
    intro h
    have bound := card_biUnion_le_card_mul (words.image record) row
      (starts.card * p + 1) (fun a ha => Nat.le_of_not_gt (fun gt => h ⟨a, ha, gt⟩))
    have sub : words ⊆ (words.image record).biUnion row := by
      intro x hx
      exact mem_biUnion.mpr ⟨record x, mem_image_of_mem _ hx, mem_filter.mpr ⟨hx, rfl⟩⟩
    exact (Nat.not_lt_of_le ((card_le_card sub).trans bound)) large
  obtain ⟨a, ha, many⟩ := big
  obtain ⟨x, hx, ex⟩ := mem_image.mp ha
  let bad (i : Start) := if ok (record x) i then
      words.filter (fun y => mix i x y = x ∨ mix i x y = y) else ∅
  have small : (starts.biUnion bad).card ≤ starts.card * p := by
    apply card_biUnion_le_card_mul
    intro i hi
    by_cases b : ok (record x) i
    · simpa only [bad, if_pos b] using rare x hx i hi b
    · simp [bad, b]
  apply Classical.byContradiction
  intro h
  have sub : row a ⊆ insert x (starts.biUnion bad) := by
    intro y hy
    obtain ⟨wy, ey⟩ := mem_filter.mp hy
    by_cases e : x = y
    · exact mem_insert.mpr (Or.inl e.symm)
    apply mem_insert.mpr
    right
    apply Classical.byContradiction
    intro escape
    apply h
    refine ⟨x, hx, y, wy, e, ex.trans ey.symm, ?_⟩
    intro i hi active
    have good : ¬(mix i x y = x ∨ mix i x y = y) := by
      intro found
      apply escape
      apply mem_biUnion.mpr
      refine ⟨i, hi, ?_⟩
      simp only [bad, if_pos active]
      exact mem_filter.mpr ⟨wy, found⟩
    exact ⟨fun hx' => good (Or.inl hx'), fun hy' => good (Or.inr hy')⟩
  have ub := (card_le_card sub).trans (card_insert_le _ _)
  exact (Nat.not_lt_of_le (ub.trans (Nat.add_le_add_right small 1))) many

#print axioms simultaneous

end LocalWindow
