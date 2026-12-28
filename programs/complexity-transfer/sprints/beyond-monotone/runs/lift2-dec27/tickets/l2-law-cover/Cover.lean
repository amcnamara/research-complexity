import Std.Tactic

/-!
Counting the score that a single cell of the common refinement can absorb.
For a law with denominator D use scores q·(#absent − #present) − D.
The real-weight proof is given in cover.md.
-/

namespace LawCover

variable {I A : Type} [DecidableEq A]

def cell (c : I → A) (a : A) (xs : List I) : Nat :=
  (xs.filter (fun x => decide (c x = a))).length

theorem absorb (d : I → Int) (B : Int) (c : I → A) (a : A)
    (xs : List I) (cap : ∀ i, d i ≤ B)
    (rest : ∀ i ∈ xs, c i ≠ a → d i ≤ 0) :
    (xs.map d).sum ≤ (cell c a xs : Int) * B := by
  induction xs with
  | nil => simp [cell]
  | cons i xs ih =>
    have bound := ih (fun j hj => rest j (List.mem_cons_of_mem i hj))
    by_cases ha : c i = a
    · have h : cell c a (i :: xs) = cell c a xs + 1 := by simp [cell, ha]
      rw [List.map_cons, List.sum_cons, h, Int.natCast_add, Int.natCast_one,
        Int.add_mul, Int.one_mul]
      have := cap i
      omega
    · have h : cell c a (i :: xs) = cell c a xs := by simp [cell, ha]
      rw [List.map_cons, List.sum_cons, h]
      have := rest i (by simp) ha
      omega

/-- Every candidate cell misses a strictly positive score. -/
theorem outside (d : I → Int) (B : Int) (c : I → A) (xs : List I)
    (cap : ∀ i, d i ≤ B)
    (gap : ∀ a, (cell c a xs : Int) * B < (xs.map d).sum) (a : A) :
    ∃ i ∈ xs, c i ≠ a ∧ 0 < d i := by
  apply Classical.byContradiction
  intro h
  apply (Int.not_lt.mpr (absorb d B c a xs cap ?_)) (gap a)
  intro i hi ne
  exact Int.not_lt.mp (fun pos => h ⟨i, hi, ne, pos⟩)

/-- Find one partition for which every block has an outside positive score. -/
theorem select {R : Type} (d : I → Int) (B : Int) (xs : List I)
    (c : I → A) (start : A) (digit : R → A → Nat)
    (separate : ∀ a b, a ≠ b → ∃ r, digit r a ≠ digit r b)
    (cap : ∀ i, d i ≤ B)
    (gap : ∀ a, (cell c a xs : Int) * B < (xs.map d).sum) :
    ∃ r, ∀ j, ∃ i ∈ xs, digit r (c i) ≠ j ∧ 0 < d i := by
  obtain ⟨u, hu, _, pu⟩ := outside d B c xs cap gap start
  obtain ⟨v, hv, ne, pv⟩ := outside d B c xs cap gap (c u)
  obtain ⟨r, hr⟩ := separate (c v) (c u) ne
  refine ⟨r, ?_⟩
  intro j
  by_cases eq : digit r (c u) = j
  · exact ⟨v, hv, fun f => hr (f.trans eq.symm), pv⟩
  · exact ⟨u, hu, eq, pu⟩

#print axioms absorb
#print axioms outside
#print axioms select
end LawCover
