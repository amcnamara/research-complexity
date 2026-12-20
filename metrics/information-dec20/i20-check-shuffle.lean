import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset

/-! Conditional iid copies given a shared cell. Off the support of p
the joint kernel is zero, even in a null cell. -/
namespace ShuffleReview
open Finset
variable {T L : Type*} [Fintype T] [DecidableEq L]

noncomputable def mass (p : T → ℝ) (cell : T → L) (i : T) :=
  ∑ j, if cell i = cell j then p j else 0

noncomputable def joint (p : T → ℝ) (cell : T → L) (i j : T) :=
  p i / mass p cell i * (if cell i = cell j then p j else 0)

lemma lower {p : T → ℝ} (cell : T → L) (pos : ∀ j, 0 ≤ p j) (i : T) :
    p i ≤ mass p cell i := by
  have bound := single_le_sum (s := univ)
    (f := fun j => if cell i = cell j then p j else (0:ℝ))
    (fun j _ => by dsimp; split; exact pos j; exact le_rfl) (mem_univ i)
  simpa [mass] using bound

theorem marginal {p : T → ℝ} (cell : T → L) (pos : ∀ j, 0 ≤ p j) (i : T) :
    ∑ j, joint p cell i j = p i := by
  unfold joint
  rw [← mul_sum]
  change p i / mass p cell i * mass p cell i = _
  rcases (pos i).eq_or_lt with h|h
  · rw [← h, zero_div, zero_mul]
  exact div_mul_cancel₀ _ (h.trans_le (lower cell pos i)).ne'

theorem pair {p : T → ℝ} (cell : T → L) (pos : ∀ j, 0 ≤ p j)
    (total : ∑ j, p j = 1) (i j : T) (same : cell i = cell j) :
    p i * p j ≤ joint p cell i j := by
  unfold joint
  rw [if_pos same]
  rcases (pos i).eq_or_lt with h|h
  · simp [← h]
  have hm := h.trans_le (lower cell pos i)
  have atMost : mass p cell i ≤ 1 := by
    refine le_trans ?_ total.le
    exact sum_le_sum fun k _ => by split; exact le_rfl; exact pos k
  exact mul_le_mul_of_nonneg_right ((le_div_iff₀ hm).mpr
    (mul_le_of_le_one_right h.le atMost)) (pos j)

#print axioms marginal
#print axioms pair
end ShuffleReview
