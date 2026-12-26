import Mathlib.Data.Matrix.Rank
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/-!
A directed bound on conflict-free fillings forces one square of conflicting
crosses. The relation includes the diagonal. No symmetry assumption is used.
-/

namespace SoundSplice

open Finset

variable {ι : Type} (good : ι → ι → Prop)

theorem square [DecidableRel good] (s : Finset ι) (d : ℕ) (self : ∀ x ∈ s, good x x)
    (out : ∀ x ∈ s, (s.filter (good x)).card ≤ d) :
    ∃ t ⊆ s, s.card ≤ 2 * d * t.card ∧
      ∀ x ∈ t, ∀ y ∈ t, x ≠ y → ¬good x y := by
  classical
  induction' s using Finset.strongInductionOn with s ih
  by_cases hs : s.Nonempty
  · have eq : (∑ x ∈ s, (s.filter fun y => good y x).card) =
        ∑ y ∈ s, (s.filter (good y)).card := by
      simp_rw [Finset.card_filter]
      rw [Finset.sum_comm]
    have hin : ∃ x ∈ s, (s.filter fun y => good y x).card ≤ d := by
      apply Classical.byContradiction
      intro hno
      have gt : ∀ x ∈ s, d < (s.filter fun y => good y x).card :=
        fun x hx => lt_of_not_ge (fun he => hno ⟨x,hx,he⟩)
      have lt := Finset.sum_lt_sum_of_nonempty hs gt
      rw [eq] at lt
      exact (not_lt_of_ge (Finset.sum_le_sum out)) lt
    obtain ⟨x,hx,hsmall⟩ := hin
    let u := s.filter (good x) ∪ s.filter fun y => good y x
    have hu : u.card ≤ 2 * d := by
      rw [two_mul]
      exact (card_union_le _ _).trans (Nat.add_le_add (out x hx) hsmall)
    have xu : x ∈ u := mem_union_left _ (mem_filter.mpr ⟨hx, self x hx⟩)
    have smaller : s \ u ⊂ s :=
      ⟨sdiff_subset, fun h => (mem_sdiff.mp (h hx)).2 xu⟩
    obtain ⟨t,ht,hn,htwo⟩ := ih _ smaller
      (fun y hy => self y (smaller.1 hy))
      (fun y hy => (card_le_card (filter_subset_filter _ smaller.1)).trans
        (out y (smaller.1 hy)))
    have fresh : ∀ y ∈ t, y ∈ s ∧ y ∉ u := fun _ hy => mem_sdiff.mp (ht hy)
    have xn : x ∉ t := fun h => (fresh x h).2 xu
    refine ⟨insert x t, insert_subset hx (Subset.trans ht smaller.1), ?_, ?_⟩
    · rw [card_insert_of_not_mem xn, Nat.mul_succ]
      exact card_le_card_sdiff_add_card.trans (Nat.add_le_add hn hu)
    · intro a ha b hb ne
      rcases mem_insert.mp ha with rfl|ha' <;> rcases mem_insert.mp hb with rfl|hb'
      · exact absurd rfl ne
      · exact fun h => (fresh b hb').2 (mem_union_left _ (mem_filter.mpr ⟨(fresh b hb').1,h⟩))
      · exact fun h => (fresh a ha').2 (mem_union_right _ (mem_filter.mpr ⟨(fresh a ha').1,h⟩))
      · exact htwo _ ha' _ hb' ne
  · rw [not_nonempty_iff_eq_empty.mp hs]
    exact ⟨∅, Subset.rfl, by simp⟩

/-- The entries below correspond only to the selected square.
A missed diagonal must be nonzero. A conflicting cross must be zero. -/
theorem fullRank {F : Type} [Field F] [Fintype ι] (M : Matrix ι ι F)
    (required : ∀ i, M i i ≠ 0) (zero : ∀ i j, ¬good i j → M i j = 0)
    (cross : ∀ i j, i ≠ j → ¬good i j) :
    M.rank = Fintype.card ι := by
  classical
  have he : M = Matrix.diagonal (fun i => M i i) := by
    ext i j
    by_cases h : i = j
    · subst j
      simp
    · rw [Matrix.diagonal_apply_ne _ h, zero i j (cross i j h)]
  rw [he, Matrix.rank_diagonal]
  exact Fintype.card_congr (Equiv.subtypeUnivEquiv required)

#print axioms square
#print axioms fullRank

end SoundSplice
