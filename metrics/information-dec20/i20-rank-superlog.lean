import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace RankSuperlog
open Finset

/-- The factorization counts upward changes after subtracting the one
net downward change. Each product on the right is nonnegative for signs. -/
theorem pathCost (n : ℕ) (s : ℕ → ℝ) (start : s 0 = 1) (stop : s n = -1) :
    (∑ i ∈ range n, (1-s i*s (i+1))/2) - 1 =
    2 * ∑ i ∈ range n, ((1-s i)/2) * ((1+s (i+1))/2) := by
  have decomp (i : ℕ) :
      (1-s i*s (i+1))/2 =
      2*(((1-s i)/2)*((1+s (i+1))/2)) + (s i - s (i+1))*(1/2) := by ring
  simp_rw [decomp]
  rw [sum_add_distrib, ← sum_mul, ← mul_sum, sum_range_sub', start, stop]
  ring

/-- Modulating the frequency by the masks at the opposite slots
keeps only deviations, each of which requires a full-period row. -/
theorem deviations {ι : Type*} [Fintype ι] (x y : ι → Bool)
    (full : Finset ι) (t : ℕ) (small : full.card ≤ t)
    (period : ∀ i, i ∉ full → x i = y i) :
    (univ.filter (fun i => x i ≠ y i)).card ≤ t := by
  apply le_trans _ small
  apply card_le_card
  intro i hi
  by_contra off
  exact (mem_filter.mp hi).2 (period i off)

/-- The symmetric difference of three small shores is contained in
their union. When its boundary is empty, connectivity makes it empty. -/
theorem shores {ι : Type*} [Fintype ι] [DecidableEq ι]
    (A B C T : Finset ι)
    (ha : 4*A.card < Fintype.card ι) (hb : 4*B.card < Fintype.card ι)
    (hc : 4*C.card < Fintype.card ι) (sub : T ⊆ A ∪ B ∪ C)
    (connected : T = ∅ ∨ T = univ) : T = ∅ := by
  rcases connected with empty | all
  · exact empty
  have ht := card_le_card sub
  rw [all, card_univ] at ht
  linarith [card_union_le A B, card_union_le (A ∪ B) C]

/-- With one signed representative column per class the low-degree
moment form is positive. Columns vanish outside their classes. -/
theorem moment {ι κ : Type*} [Fintype ι] [Fintype κ]
    (M : ι → ι → ℝ) (v : κ → ι → ℝ)
    (pair : ∀ i j, M i j = ∑ k, v k i * v k j) (a : ι → ℝ) :
    0 ≤ ∑ i, ∑ j, a i * a j * M i j := by
  have rearrange (i j : ι) :
      a i * a j * M i j = ∑ k, (a i*v k i)*(a j*v k j) := by
    rw [pair, mul_sum]
    exact sum_congr rfl fun k _ => by ring
  simp_rw [rearrange]
  have flip (i : ι) :
      (∑ j, ∑ k, (a i*v k i)*(a j*v k j)) =
      ∑ k, ∑ j, (a i*v k i)*(a j*v k j) := sum_comm
  simp_rw [flip]
  rw [sum_comm]
  refine sum_nonneg fun k _ => ?_
  simp_rw [← mul_sum]
  rw [← sum_mul]
  exact mul_self_nonneg _

#print axioms pathCost
#print axioms deviations
#print axioms shores
#print axioms moment
end RankSuperlog
