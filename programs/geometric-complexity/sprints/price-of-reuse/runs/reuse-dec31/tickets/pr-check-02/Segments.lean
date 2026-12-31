import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
The diagonal bound takes a different ordinary register experiment at
each index. One segment setting for each column must work across all rows.
-/
namespace SegmentReview
open Finset

variable {E G : Type*} [Fintype E] [Fintype G]

/-- Aggregate accounting for a common prefix and the remaining readings.
Here gap is an upper bound obtained by comparing the old end point with a
start minimizer. Each delta is an elementary reading difference. -/
theorem prefix_bound {J : Type*} [Fintype J] (weight delta : J → ℝ)
    (oldEnd oldStart factor gap M : ℝ)
    (same : oldEnd = oldStart) (hw : ∀ j, 0 ≤ weight j) (hd : ∀ j, delta j ≤ M)
    (diff : gap = factor * (oldEnd - oldStart) + ∑ j, weight j * delta j) :
    gap ≤ M * ∑ j, weight j := by
  rw [diff, same, sub_self, mul_zero, zero_add, mul_sum]
  exact sum_le_sum fun j _ => (mul_le_mul_of_nonneg_left (hd j) (hw j)).trans
    (mul_comm _ _).le

def Tests (A : E → E → ℝ) (x : E → ℝ) : Prop :=
  (∀ e, 0 ≤ x e) ∧ ∀ u v : E → ℝ, (∀ e, 0 ≤ u e) → (∀ f, 0 ≤ v f) →
    (∀ e f, u e * v f ≤ A e f) → ∑ e, x e * (u e * v e / A e e) ≤ 1

/-- b is the price on one unit of a segment. Its setting s is in [0,1].
A witness is the fresh register bit paired with data in the start mask
and outside the end mask. It gives b = -c and forces the end setting 0. -/
theorem ceiling (A old : E → E → ℝ) (b s : E → G → ℝ) (M : ℝ)
    (c : E → ℝ) (hM : 0 < M) (hc : ∀ e, 0 < c e)
    (hs : ∀ f i, 0 ≤ s f i ∧ s f i ≤ 1) (ho : ∀ e f, 0 ≤ old e f)
    (width : ∀ e, old e e ≤ M * c e)
    (flip : ∀ e, ∃ i, b e i = -c e ∧ s e i = 0)
    (table : ∀ e f, A e f = old e f + ∑ i,
      (M * max (b e i) 0 * s f i + M * max (-b e i) 0 * (1 - s f i)))
    (x : E → ℝ) (test : Tests A x) :
    (∀ e, 0 < A e e) ∧ ∑ e, x e ≤ 4 * (Fintype.card G : ℝ) := by
  let p := fun i e => M * max (b e i) 0
  let n := fun i e => M * max (-b e i) 0
  let B := fun i e f => p i e * s f i + n i e * (1 - s f i)
  have hp (i : G) (e : E) : 0 ≤ p i e := mul_nonneg hM.le (le_max_right _ _)
  have hn (i : G) (e : E) : 0 ≤ n i e := mul_nonneg hM.le (le_max_right _ _)
  have hb (i : G) (e f : E) : 0 ≤ B i e f :=
    add_nonneg (mul_nonneg (hp i e) (hs f i).1)
      (mul_nonneg (hn i e) (sub_nonneg.mpr (hs f i).2))
  have one (i : G) (e f : E) : B i e f ≤ ∑ j, B j e f :=
    single_le_sum (f := fun j => B j e f) (fun j _ => hb j e f) (mem_univ i)
  have eq (e f : E) : A e f = old e f + ∑ j, B j e f := table e f
  have dominated (i : G) (e f : E) : B i e f ≤ A e f := by
    rw [eq]
    exact (one i e f).trans (le_add_of_nonneg_left (ho e f))
  have diag (e : E) : 0 < A e e ∧ A e e ≤ 2 * ∑ i, B i e e := by
    obtain ⟨i, hi, hz⟩ := flip e
    have hit : B i e e = M * c e := by
      simp only [B, n, hz, hi, neg_neg, max_eq_left (hc e).le,
        mul_zero, sub_zero, mul_one, zero_add]
    have cover := one i e e
    rw [hit] at cover
    constructor <;> linarith only [eq e e, ho e e, mul_pos hM (hc e), width e, cover]
  have per (i : G) : ∑ e, x e * (B i e e / A e e) ≤ 2 := by
    have plus := test.2 (p i) (fun f => s f i) (hp i) (fun f => (hs f i).1)
      (fun e f => (le_add_of_nonneg_right (mul_nonneg (hn i e)
        (sub_nonneg.mpr (hs f i).2))).trans (dominated i e f))
    have minus := test.2 (n i) (fun f => 1 - s f i) (hn i)
      (fun f => sub_nonneg.mpr (hs f i).2)
      (fun e f => (le_add_of_nonneg_left (mul_nonneg (hp i e)
        (hs f i).1)).trans (dominated i e f))
    simp only [B, add_div, mul_add, sum_add_distrib]
    linarith only [plus, minus]
  refine ⟨fun e => (diag e).1, ?_⟩
  calc
    ∑ e, x e ≤ ∑ e, 2 * ∑ i, x e * (B i e e / A e e) := by
      apply sum_le_sum
      intro e _
      have half : 1 ≤ 2 * ((∑ i, B i e e) / A e e) := by
        rw [← mul_div_assoc, le_div_iff₀ (diag e).1, one_mul]
        exact (diag e).2
      rw [← mul_sum, mul_left_comm]
      simp_rw [div_eq_mul_inv] at half ⊢
      rw [← sum_mul]
      exact le_mul_of_one_le_right (test.1 e) half
    _ = 2 * ∑ i, ∑ e, x e * (B i e e / A e e) := by rw [← mul_sum, sum_comm]
    _ ≤ 2 * ∑ _i : G, (2 : ℝ) :=
      mul_le_mul_of_nonneg_left (sum_le_sum fun i _ => per i) (by norm_num)
    _ = 4 * (Fintype.card G : ℝ) := by rw [sum_const, card_univ, nsmul_eq_mul]; ring

#print axioms prefix_bound
#print axioms ceiling
end SegmentReview
