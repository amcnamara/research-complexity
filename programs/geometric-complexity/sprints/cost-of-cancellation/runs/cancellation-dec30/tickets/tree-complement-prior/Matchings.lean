import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.Card
import Mathlib.Algebra.BigOperators.Ring.Finset

namespace TreeMatchings

open Finset

/-- Summing the centered point matrices against the proposed
    change of matching values returns exactly that change. -/
theorem center {K : Type} [Fintype K] [DecidableEq K] (D : K → K → ℝ)
    (rows : ∀ i, ∑ j, D i j = 0) (cols : ∀ j, ∑ i, D i j = 0)
    (c : ℝ) (x y : K) :
    (∑ i, ∑ j, D i j * ((if i = x then 1 else 0) - c) *
                         ((if j = y then 1 else 0) - c)) = D x y := by
  have inner (i : K) :
      (∑ j, D i j * ((if i = x then 1 else 0) - c) *
          ((if j = y then 1 else 0) - c)) =
        D i y * ((if i = x then 1 else 0) - c) := by
    simp_rw [mul_sub, sum_sub_distrib]
    simp [mul_ite, ← sum_mul, rows]
  simp_rw [inner, mul_sub, sum_sub_distrib]
  simp [mul_ite, ← sum_mul, cols]

variable {J : Type}

/-- The available tail mass suffices simultaneously for all the
    coordinates if it is positive wherever the donor is positive. -/
theorem spend (s : Finset J) (donor tail : J → ℝ)
    (nn : ∀ j, 0 ≤ tail j) (covers : ∀ j, 0 < donor j → 0 < tail j) :
    ∃ ε : ℝ, 0 < ε ∧ ε ≤ 1 ∧ ∀ j ∈ s, ε * donor j ≤ tail j := by
  classical
  induction s using Finset.induction_on with
  | empty => exact ⟨1, one_pos, le_rfl, by simp⟩
  | @insert j s _ ih =>
    obtain ⟨d, hd, hd1, old⟩ := ih
    obtain ⟨ε, hε, hεd, h⟩ : ∃ ε : ℝ, 0 < ε ∧ ε ≤ d ∧ ε * donor j ≤ tail j := by
      by_cases h : 0 < donor j
      · exact ⟨min d (tail j / donor j), lt_min hd (div_pos (covers j h) h),
          min_le_left _ _, (le_div_iff₀ h).mp (min_le_right _ _)⟩
      · exact ⟨d, hd, le_rfl, (mul_nonpos_of_nonneg_of_nonpos hd.le
          (le_of_not_gt h)).trans (nn j)⟩
    refine ⟨ε, hε, hεd.trans hd1, ?_⟩
    intro k hk
    rcases mem_insert.mp hk with rfl | hs
    · exact h
    · by_cases hp : 0 ≤ donor k
      · exact (mul_le_mul_of_nonneg_right hεd hp).trans (old k hs)
      · exact (mul_nonpos_of_nonneg_of_nonpos hε.le
          (le_of_not_ge hp)).trans (nn k)

/-- Each block of two positions consumes a different matching slot.
    The hypotheses encode lexicographic optimality against the
    redistribution and that the tail includes all later donors. -/
theorem count {I : Type} [Fintype I] [LinearOrder I] [Fintype J]
    (donor tail : I → J → ℝ) (nn : ∀ i j, 0 ≤ tail i j)
    (later : ∀ i l, i < l → ∀ j, donor l j ≤ tail i j)
    (optimal : ∀ i (ε : ℝ), 0 < ε → ε ≤ 1 → (∀ j, ε * donor i j ≤ tail i j) → False) :
    Fintype.card I ≤ Fintype.card J := by
  have witness (i : I) : ∃ j, 0 < donor i j ∧ ¬ 0 < tail i j := by
    by_contra h
    obtain ⟨ε, hε, hε1, hle⟩ := spend univ (donor i) (tail i) (nn i) (by
      intro j hj
      by_contra bad
      exact h ⟨j, hj, bad⟩)
    exact optimal i ε hε hε1 fun j => hle j (mem_univ j)
  choose a ha using witness
  have sep (i l : I) (h : i < l) : a i ≠ a l := by
    intro same
    apply (ha i).2
    rw [same]
    exact lt_of_lt_of_le (ha l).1 (later i l h (a l))
  apply Fintype.card_le_of_injective a
  intro i l e
  rcases lt_trichotomy i l with lt | eq | gt
  · exact (sep i l lt e).elim
  · exact eq
  · exact (sep l i gt e.symm).elim

#print axioms center
#print axioms spend
#print axioms count

end TreeMatchings
