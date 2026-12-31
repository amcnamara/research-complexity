import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

/-! Private functions on the chosen switches. All other groups are
    fixed. For any desired sign pattern, orient the summands so that
    their own switch has positive gain towards that pattern at the
    sampled context. -/
namespace Switches
open Finset

variable {I X : Type*} [DecidableEq I]

/-- Errors from changing the context on the two sides of the desired
    switch cost two row sums. Other functions cost one column sum. -/
theorem rise [Fintype I] (f : I → X → ℝ) (b : I → I → ℝ) (d : ℝ) (hd : 0 < d)
    (i : I) (before after left right : X)
    (gain : d ≤ f i right - f i left)
    (row : ∑ j ∈ univ.erase i, b i j ≤ d/4)
    (col : ∑ j ∈ univ.erase i, b j i ≤ d/4)
    (low : f i before - f i left ≤ ∑ j ∈ univ.erase i, b i j)
    (high : f i right - f i after ≤ ∑ j ∈ univ.erase i, b i j)
    (other : ∀ j ∈ univ.erase i, f j before - f j after ≤ b j i) :
    (∑ j, f j before) < ∑ j, f j after := by
  have side := Finset.sum_le_sum other
  rw [Finset.sum_sub_distrib] at side
  rw [← Finset.sum_erase_add _ _ (mem_univ i), ← Finset.sum_erase_add _ _ (mem_univ i)]
  linarith only [side, hd, row, col, low, high, gain]

/-- The total deviation over selected entries controls both bad rows
    and bad columns. Removing a switch deletes both its row and column. -/
theorem trim (s : Finset I) (b : I → I → ℝ) (pos : ∀ i j, 0 ≤ b i j)
    (d : ℝ) (hd : 0 < d)
    (small : 16 * (∑ i ∈ s, ∑ j ∈ s, b i j) ≤ s.card * d) :
    ∃ t ⊆ s, s.card ≤ 2*t.card ∧
      ∀ i ∈ t, (∑ j ∈ t, b i j) ≤ d/4 ∧ (∑ j ∈ t, b j i) ≤ d/4 := by
  let a (i : I) := (∑ j ∈ s, b i j) + ∑ j ∈ s, b j i
  have rows : ∑ i ∈ s, a i = 2 * ∑ i ∈ s, ∑ j ∈ s, b i j := by
    simp only [a, Finset.sum_add_distrib]
    rw [Finset.sum_comm (s := s) (t := s) (f := fun i j => b j i)]
    ring
  let t := s.filter (fun i => a i ≤ d/4)
  have ts : t ⊆ s := filter_subset _ _
  refine ⟨t, ts, ?_, ?_⟩
  · have cost : (s \ t).card * (d/4) ≤ ∑ i ∈ s \ t, a i := by
      have l : ∀ i ∈ s \ t, d/4 ≤ a i := by
        intro i hi
        obtain ⟨hs, hn⟩ := mem_sdiff.mp hi
        exact le_of_not_ge (fun he => hn (mem_filter.mpr ⟨hs, he⟩))
      simpa only [sum_const, nsmul_eq_mul] using Finset.sum_le_sum l
    have more : (∑ i ∈ s \ t, a i) ≤ ∑ i ∈ s, a i :=
      sum_le_sum_of_subset_of_nonneg sdiff_subset (fun i _ _ =>
        add_nonneg (sum_nonneg (fun j _ => pos i j)) (sum_nonneg (fun j _ => pos j i)))
    have count : ((s \ t).card : ℝ) + t.card = s.card := by
      exact_mod_cast card_sdiff_add_card_eq_card ts
    have key : (s.card : ℝ) ≤ 2*(t.card : ℝ) := by
      apply le_of_mul_le_mul_right _ hd
      nlinarith only [cost, more, rows, small, congrArg (fun x => x * d) count]
    exact_mod_cast key
  · intro i hi
    have h := (mem_filter.mp hi).2
    have lim : (∑ j ∈ s, b i j) + (∑ j ∈ s, b j i) ≤ d/4 := h
    constructor
    · exact (sum_le_sum_of_subset_of_nonneg ts (fun j _ _ => pos i j)).trans
        ((le_add_of_nonneg_right (sum_nonneg (fun j _ => pos j i))).trans lim)
    · exact (sum_le_sum_of_subset_of_nonneg ts (fun j _ _ => pos j i)).trans
        ((le_add_of_nonneg_left (sum_nonneg (fun j _ => pos i j))).trans lim)

#print axioms rise
#print axioms trim
end Switches
