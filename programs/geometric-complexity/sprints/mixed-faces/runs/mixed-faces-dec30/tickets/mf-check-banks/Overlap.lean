import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset

/-! Double counting on the full rectangle of independent left and right words. -/
namespace MixedFaces
open Finset

variable {I X : Type} [Fintype I] [Fintype X] [DecidableEq I]

def uses (S : X → Finset I) (i : I) : ℝ :=
  ∑ x, if i ∈ S x then 1 else 0

omit [Fintype I] in
theorem uses_nonneg (S : X → Finset I) (i : I) : 0 ≤ uses S i := by
  unfold uses
  exact sum_nonneg fun x _ => by split <;> simp

theorem load_bound (S : X → Finset I) {T : ℝ} (cap : ∀ x, ((S x).card : ℝ) ≤ T) :
    ∑ i, uses S i ≤ Fintype.card X * T := by
  unfold uses
  rw [sum_comm]
  have h := sum_le_sum (s := univ) (fun x _ => cap x)
  simpa only [sum_boole, filter_mem_eq_inter, univ_inter, sum_const, card_univ, nsmul_eq_mul]
    using h

theorem pairs (S R : X → Finset I) (H : Finset I) :
    (∑ x, ∑ y, (((S x ∩ R y) \ H).card : ℝ)) =
      ∑ i ∈ univ \ H, uses S i * uses R i := by
  have count (x y : X) :
      (((S x ∩ R y) \ H).card : ℝ) = ∑ i ∈ univ \ H,
        (if i ∈ S x then (1 : ℝ) else 0) * (if i ∈ R y then 1 else 0) := by
    simp_rw [ite_mul, one_mul, zero_mul, ← ite_and, sum_boole]
    congr 2
    ext i
    simp [and_comm]
  simp_rw [count, uses, sum_mul, mul_sum]
  conv_rhs => rw [sum_comm]
  exact sum_congr rfl fun _ _ => sum_comm

/-- Remove at most K heavily used slots by looking at S alone.
    No truncation or regularity assumption on the actual slack values. -/
theorem small_tail [Nonempty X] (S R : X → Finset I) {T K : ℝ}
    (ht : 0 < T) (hk : 0 ≤ K)
    (left : ∀ x, ((S x).card : ℝ) ≤ T) (right : ∀ y, ((R y).card : ℝ) ≤ T) :
    ∃ H : Finset I, (H.card : ℝ) ≤ K ∧
      K * (∑ x, ∑ y, (((S x ∩ R y) \ H).card : ℝ)) ≤ ((Fintype.card X : ℝ) * T)^2 := by
  let L := (Fintype.card X : ℝ) * T
  have hl : 0 < L := mul_pos (by exact_mod_cast Fintype.card_pos) ht
  let H := univ.filter fun i => L < K * uses S i
  have bound (F : Finset I) (A : X → Finset I) (c : ∀ x, ((A x).card : ℝ) ≤ T) :
      ∑ i ∈ F, uses A i ≤ L :=
    (sum_le_sum_of_subset_of_nonneg (subset_univ F) fun i _ _ =>
      uses_nonneg A i).trans (load_bound A c)
  refine ⟨H, ?_, ?_⟩
  · apply le_of_mul_le_mul_right _ hl
    calc
      (H.card : ℝ) * L = ∑ _i ∈ H, L := by rw [sum_const, nsmul_eq_mul]
      _ ≤ ∑ i ∈ H, K * uses S i := sum_le_sum fun _ hi => (mem_filter.mp hi).2.le
      _ ≤ K * L := by rw [← mul_sum]; exact mul_le_mul_of_nonneg_left (bound H S left) hk
  · rw [pairs, mul_sum, sq]
    calc
      _ ≤ ∑ i ∈ univ \ H, L * uses R i := by
        refine sum_le_sum fun i hi => ?_
        have hc : K * uses S i ≤ L := le_of_not_gt fun h =>
          (mem_sdiff.mp hi).2 (mem_filter.mpr ⟨mem_univ _, h⟩)
        rw [← mul_assoc]
        exact mul_le_mul_of_nonneg_right hc (uses_nonneg R i)
      _ ≤ L * L := by rw [← mul_sum]; exact mul_le_mul_of_nonneg_left (bound _ R right) hl.le

#print axioms small_tail
end MixedFaces
