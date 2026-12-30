import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Independent block-marginal witness for the listed changes.
    Capacities and singles are in units of M. -/
namespace RepairBlocks
open Finset

variable {I K Ω : Type*}

/-- One local distribution may be chosen separately in each block.
The two moment equalities here are imposed only on the selected sub-block. -/
theorem block [Fintype Ω] (Y : Finset I) (C : I → I → ℝ)
    (mass : Ω → ℝ) (bit : Ω → I → ℝ)
    (pos : ∀ u, 0 ≤ mass u) (total : ∑ u, mass u ≤ 1)
    (first : ∀ i ∈ Y, C i i = ∑ u, mass u * bit u i)
    (second : ∀ i ∈ Y, ∀ j ∈ Y, C i j = ∑ u, mass u * bit u i * bit u j) :
    ∑ i ∈ Y, (2*C i i - ∑ j ∈ Y, C i j) ≤ 1 := by
  have row (i : I) (hi : i ∈ Y) : ∑ j ∈ Y, C i j =
      ∑ u, mass u * bit u i * (∑ j ∈ Y, bit u j) := by
    rw [sum_congr rfl (second i hi), sum_comm]
    simp only [mul_sum]
  calc
    _ = ∑ i ∈ Y, ∑ u, mass u * (2*bit u i - bit u i*(∑ j ∈ Y, bit u j)) := by
      apply sum_congr rfl
      intro i hi
      rw [row i hi, first i hi, mul_sum, ← sum_sub_distrib]
      apply sum_congr rfl
      intro u _
      ring
    _ = ∑ u, mass u * (2*(∑ i ∈ Y, bit u i) - (∑ i ∈ Y, bit u i)^2) := by
      rw [sum_comm]
      apply sum_congr rfl
      intro u _
      rw [← mul_sum, sum_sub_distrib, ← mul_sum, ← sum_mul, sq]
    _ ≤ ∑ u, mass u := by
      apply sum_le_sum
      intro u _
      have sq0 := sq_nonneg ((∑ i ∈ Y, bit u i)-1)
      linarith only [mul_nonneg (pos u) sq0]
    _ ≤ 1 := total

/-- A cut sees only external directed edges. Deduct every internal capacity
    from the row bound, then retain only internal capacities in the same block. -/
theorem cut [Fintype I] [Fintype K] [DecidableEq K] (Y : Finset I) (color : I → K)
    (n : ℝ) (s : I → ℝ) (d C : I → I → ℝ)
    (antisymm : ∀ i j, d i j = -d j i)
    (pos : ∀ i j, 0 ≤ C i j)
    (box : ∀ i j, d i j ≤ C i j)
    (budget : ∀ i, ∑ j, C i j ≤ n*s i + 2*C i i)
    (localBound : ∀ e, ∑ i ∈ Y.filter (fun i => color i = e),
      (2*C i i - ∑ j ∈ Y.filter (fun j => color j = e), C i j) ≤ 1) :
    ∑ i ∈ Y, ((∑ j, d i j) - n*s i) ≤ (Fintype.card K : ℝ) := by
  classical
  have cancel : ∑ i ∈ Y, ∑ j ∈ Y, d i j = 0 := by
    have opp : ∑ i ∈ Y, ∑ j ∈ Y, d i j = ∑ i ∈ Y, ∑ j ∈ Y, -d i j := by
      rw [sum_comm]
      exact sum_congr rfl fun j _ => sum_congr rfl fun i _ => antisymm i j
    simp only [sum_neg_distrib] at opp
    linarith only [opp]
  have row (i : I) : (∑ j, d i j) - n*s i ≤
      (∑ j ∈ Y, d i j) + (2*C i i - ∑ j ∈ Y, C i j) := by
    have out : ∑ j ∈ Yᶜ, d i j ≤ ∑ j ∈ Yᶜ, C i j :=
      sum_le_sum fun j _ => box i j
    linarith only [out, budget i, Y.sum_add_sum_compl (d i), Y.sum_add_sum_compl (C i)]
  calc
    _ ≤ ∑ i ∈ Y, ((∑ j ∈ Y, d i j) + (2*C i i - ∑ j ∈ Y, C i j)) :=
      sum_le_sum fun i _ => row i
    _ = ∑ e, ∑ i ∈ Y.filter (fun i => color i = e), (2*C i i - ∑ j ∈ Y, C i j) := by
      rw [sum_add_distrib, cancel, zero_add, Y.sum_fiberwise color]
    _ ≤ ∑ _e : K, (1 : ℝ) := by
      apply sum_le_sum
      intro e _
      refine le_trans ?_ (localBound e)
      exact sum_le_sum fun i _ => sub_le_sub_left
        (sum_le_sum_of_subset_of_nonneg (filter_subset _ _) fun j _ _ => pos i j) _
    _ = _ := by simp

/-- Decode a separated list even when the old summand has positive dimension.
A common translation, such as the all-ones display, has already been removed. -/
theorem decode {u v a b : I → ℝ} (scale : ℝ)
    (apart : u ≠ v → ∃ i, scale ≤ |u i-v i|) (diam : ∀ i, |a i-b i| < scale)
    (same : ∀ i, u i+a i = v i+b i) : u = v ∧ a = b := by
  have eq : u = v := by
    by_contra ne
    obtain ⟨i, hi⟩ := apart ne
    have sub : a i - b i = -(u i-v i) := by linarith only [same i]
    have d := diam i
    rw [sub, abs_neg] at d
    exact (not_lt.mpr hi) d
  refine ⟨eq, ?_⟩
  subst v
  exact funext fun i => add_left_cancel (same i)

/-- A single signed price on two opposite bound slacks. Take the mixture
    before the absolute values. The changes may cancel completely. -/
theorem pair [Fintype K] (w : ℝ) (r d : K → ℝ) :
    |∑ k, r k * (max w 0 * (-d k))| + |∑ k, r k * (max (-w) 0 * d k)| =
      |w| * |∑ k, r k * d k| := by
  have up : (∑ k, r k * (max w 0 * (-d k))) = -(max w 0 * (∑ k, r k * d k)) := by
    rw [mul_sum, ← sum_neg_distrib]
    exact sum_congr rfl fun k _ => by ring
  have lo : (∑ k, r k * (max (-w) 0 * d k)) = max (-w) 0 * (∑ k, r k * d k) := by
    rw [mul_sum]
    exact sum_congr rfl fun k _ => by ring
  rw [up, lo, abs_neg, abs_mul, abs_mul, abs_of_nonneg (le_max_right w 0),
    abs_of_nonneg (le_max_right (-w) 0), ← add_mul]
  rcases le_total 0 w with h | h
  · rw [max_eq_left h, max_eq_right (neg_nonpos.mpr h), add_zero, abs_of_nonneg h]
  · rw [max_eq_right h, max_eq_left (neg_nonneg.mpr h), zero_add, abs_of_nonpos h]

theorem mixtures [Fintype I] [Fintype K] (w : I → ℝ) (r : K → ℝ) (d : K → I → ℝ) :
    ∑ i, (|∑ k, r k * (max (w i) 0 * (-d k i))| +
          |∑ k, r k * (max (-w i) 0 * d k i)|) =
      ∑ i, |w i| * |∑ k, r k * d k i| :=
  sum_congr rfl fun i _ => pair (w i) r (fun k => d k i)

#print axioms decode
#print axioms pair
#print axioms mixtures

#print axioms block
#print axioms cut
end RepairBlocks
