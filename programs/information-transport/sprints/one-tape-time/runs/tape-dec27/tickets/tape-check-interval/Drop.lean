import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/- Finite inequalities for the interval induction. For one internal cut, index
   both entry sites with their labels. Extend the witness weights by zero
   on the unused side. Each mass is measured on the side of its own entry. -/
namespace IntervalCheck

open Finset

variable {ι : Type*}

/-- A strict loss among the active entries, including both directions.
    For the original argument use whole-interval masses instead. -/
theorem drop (s : Finset ι) (p a d : ι → ℝ) (η : ℝ) (pos : 0 < η)
    (weights : ∀ j ∈ s, 0 ≤ p j) (budget : ∑ j ∈ s, p j ≤ 1)
    (small : ∀ j ∈ s, 0 ≤ d j) (restrict : ∀ j ∈ s, d j ≤ a j)
    (unit : ∀ j ∈ s, a j ≤ 1)
    (tail : 2 * η < ∑ j ∈ s, p j * a j)
    (piece : ∑ j ∈ s, p j * d j ≤ η ^ 2) :
    (s.filter (fun j => η < d j)).card < (s.filter (fun j => η < a j)).card := by
  apply card_lt_card
  constructor
  · intro j hj
    obtain ⟨mem, gt⟩ := mem_filter.mp hj
    exact mem_filter.mpr ⟨mem, gt.trans_le (restrict j mem)⟩
  · intro preserved
    have term : ∀ j ∈ s, η * (p j * a j) ≤ η ^ 2 * p j + p j * d j := by
      intro j hj
      have h : η * a j ≤ η ^ 2 + d j := by
        by_cases active : η < a j
        · have hd := (mem_filter.mp (preserved (mem_filter.mpr ⟨hj, active⟩))).2
          linarith [mul_le_mul_of_nonneg_left (unit j hj) pos.le, sq_nonneg η]
        · linarith [mul_le_mul_of_nonneg_left (le_of_not_gt active) pos.le, small j hj]
      linarith only [mul_le_mul_of_nonneg_left h (weights j hj)]
    have bound := sum_le_sum term
    rw [sum_add_distrib, ← mul_sum, ← mul_sum] at bound
    linarith only [bound, piece, mul_le_mul_of_nonneg_left budget (sq_nonneg η),
      mul_lt_mul_of_pos_left tail pos]

/-- The weights here already include each component's restricted mass.
    Their sum is the mass in the two disjoint exterior intervals. -/
theorem assembly (s : Finset ι) (w err : ι → ℝ) (η : ℝ) (r : ℕ)
    (inside omitted : ℝ) (pos : 0 ≤ η)
    (weights : ∀ j ∈ s, 0 ≤ w j) (budget : ∑ j ∈ s, w j ≤ 1)
    (samples : ∀ j ∈ s, |err j| ≤ η)
    (inductionBound : |inside| ≤ (2 + 5 * (r : ℝ)) * η)
    (tails : |omitted| ≤ 4 * η) :
    |inside + (∑ j ∈ s, w j * err j) - omitted| ≤ (2 + 5 * ((r + 1 : ℕ) : ℝ)) * η := by
  have outside : |∑ j ∈ s, w j * err j| ≤ η := by
    calc
      _ ≤ ∑ j ∈ s, |w j * err j| := abs_sum_le_sum_abs _ _
      _ ≤ ∑ j ∈ s, w j * η := by
        apply sum_le_sum
        intro j hj
        rw [abs_mul, abs_of_nonneg (weights j hj)]
        exact mul_le_mul_of_nonneg_left (samples j hj) (weights j hj)
      _ ≤ η := by
        rw [← sum_mul]
        simpa using mul_le_mul_of_nonneg_right budget pos
  rw [Nat.cast_add, Nat.cast_one, sub_eq_add_neg]
  apply (abs_add_le _ _).trans
  rw [abs_neg]
  apply (add_le_add_right (abs_add_le _ _) _).trans
  linarith only [inductionBound, outside, tails]

/-- At one fixed position-outcome atom, a strictly positive sampled
    contribution from a component forces positive original mass. -/
theorem genuine (s : Finset ι) (p mass sample : ι → ℝ)
    (weights : ∀ j ∈ s, 0 ≤ p j) (masses : ∀ j ∈ s, 0 ≤ mass j)
    (supported : ∀ j ∈ s, 0 < sample j → 0 < mass j)
    (used : 0 < ∑ j ∈ s, p j * sample j) :
    0 < ∑ j ∈ s, p j * mass j := by
  apply sum_pos' (fun j hj => mul_nonneg (weights j hj) (masses j hj))
  by_contra no
  apply (not_lt_of_ge _ used)
  apply sum_nonpos
  intro j hj
  by_cases wp : 0 < p j
  · apply mul_nonpos_of_nonneg_of_nonpos wp.le
    exact le_of_not_gt fun h => no ⟨j, hj, mul_pos wp (supported j hj h)⟩
  · rw [le_antisymm (le_of_not_gt wp) (weights j hj), zero_mul]

#print axioms drop
#print axioms assembly
#print axioms genuine

end IntervalCheck
