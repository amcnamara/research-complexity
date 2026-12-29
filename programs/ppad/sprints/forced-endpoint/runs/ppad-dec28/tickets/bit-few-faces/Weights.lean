import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Piecewise
import Mathlib.Data.Int.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- The signed test on a fixed restriction. The surrounding probability
   calculation and embedding in geometry are external to this file. -/
namespace FewFaces
open Finset
variable {α : Type} [DecidableEq α]

def weight (A B : Finset α) : ℤ :=
  (-1 : ℤ)^B.card * 2^(A.card-B.card)

def test (A : Finset α) (f : Finset α → ℤ) : ℤ :=
  ∑ B ∈ A.powerset, weight A B * f B

omit [DecidableEq α] in
theorem signed_sum (A : Finset α) : test A (fun _ => 1) = 1 := by
  unfold test weight
  simp only [mul_one]
  rw [sum_pow_mul_eq_add_pow]
  norm_num

/-- Each element of A permits a mark of cost on i and a blank of cost off i. -/
theorem split (A : Finset α) (on off : α → ℤ) :
    test A (fun B => (∏ i ∈ B, on i) * ∏ i ∈ A \ B, off i) =
    ∏ i ∈ A, (-1 * on i + 2 * off i) := by
  unfold test weight
  rw [prod_add]
  refine sum_congr rfl fun B hB => ?_
  rw [prod_mul_distrib, prod_mul_distrib, prod_const, prod_const,
      card_sdiff (mem_powerset.mp hB)]
  ring

/-- If the positive addresses U lie in A, the product in this statement
    is exactly the indicator for the transcript on subsets B of A. -/
theorem transcript (A U V : Finset α) (disj : Disjoint U V) :
    |test A (fun B => (∏ i ∈ B, if i ∈ V then (0:ℤ) else 1) *
      ∏ i ∈ A \ B, if i ∈ U then (0:ℤ) else 1)| = (2:ℤ)^(A ∩ V).card := by
  rw [split A (fun i => if i ∈ V then 0 else 1) (fun i => if i ∈ U then 0 else 1),
      abs_prod]
  have local_eq (i : α) :
      |-1 * (if i ∈ V then (0:ℤ) else 1) + 2 * (if i ∈ U then 0 else 1)| =
        if i ∈ V then (2:ℤ) else 1 := by
    by_cases h : i ∈ V
    · have hu : i ∉ U := fun hi => disjoint_left.mp disj hi h
      norm_num [h, hu]
    · by_cases hu : i ∈ U <;> norm_num [h, hu]
  simp_rw [local_eq]
  rw [prod_ite_mem A V (fun _ => (2:ℤ)), prod_const]

omit [DecidableEq α] in
theorem unsigned_sum (A : Finset α) :
    ∑ B ∈ A.powerset, (2:ℤ)^(A.card-B.card) = 3^A.card := by
  simpa using (sum_pow_mul_eq_add_pow (1:ℤ) 2 A)

/-- D = 1 - 2d is the left charge minus the right charge.
    bad B accounts for a missing half on a nonempty subset. -/
theorem board_lower (A : Finset α) (D bad : Finset α → ℤ)
    (sign : ∀ B ∈ A.powerset,
      3 - (if B = ∅ then (2:ℤ) else 0) - 2*bad B ≤ (-1:ℤ)^B.card * D B) :
    3^(A.card+1) - 2^(A.card+1) -
      2*(∑ B ∈ A.powerset, 2^(A.card-B.card)*bad B) ≤ test A D := by
  have h : (∑ B ∈ A.powerset, (3 * (2:ℤ)^(A.card-B.card) -
       (if B = ∅ then (2:ℤ)^(A.card+1) else 0) -
        2*(2^(A.card-B.card)*bad B))) ≤ test A D := by
    refine sum_le_sum fun B hB => ?_
    unfold weight
    have hb := mul_le_mul_of_nonneg_right (sign B hB)
      (show 0 ≤ (2:ℤ)^(A.card-B.card) from pow_nonneg (by norm_num) _)
    by_cases empty : B = ∅
    · subst B
      simp only [card_empty, tsub_zero, pow_zero, if_true, pow_succ] at hb ⊢
      linarith only [hb]
    · simp only [if_neg empty] at hb ⊢
      linarith only [hb]
  rw [sum_sub_distrib, sum_sub_distrib, ← mul_sum, unsigned_sum, ← mul_sum] at h
  simp only [sum_ite_eq', mem_powerset, empty_subset, if_true] at h
  rw [pow_succ (3:ℤ)]
  linarith only [h]

/-- A fictitious answer at the empty input forces a large test value
    on one of the two nonempty monochromatic families. -/
theorem monochrome (A : Finset α) (f : Finset α → ℤ) (c : ℤ)
    (nonempty : ∀ B ∈ A.powerset, B ≠ ∅ → f B = c) :
    test A f = c + 2^A.card * (f ∅ - c) := by
  have eq : test A f = (∑ B ∈ A.powerset, weight A B * 1 * c) +
      (∑ B ∈ A.powerset, if B = ∅ then (2:ℤ)^A.card * (f ∅ - c) else 0) := by
    rw [← sum_add_distrib]
    refine sum_congr rfl fun B hB => ?_
    by_cases empty : B = ∅
    · subst B
      simp [weight]
      ring
    · rw [nonempty B hB empty, if_neg empty, mul_one, add_zero]
  rw [eq, ← sum_mul]
  change test A (fun _ => 1) * c + _ = _
  simp [signed_sum]

theorem vote (d : ℤ) :
    max d 0 + min (1 - d) 0 = if 0 < d then 1 else 0 := by
  split <;> omega

theorem slot_bias (a b : ℤ) :
    let d := 3*(a-b)-1
    (if b < a then 2 ≤ d ∧ 1-d ≤ -1 else d ≤ -1 ∧ 2 ≤ 1-d) := by
  dsimp
  split <;> omega

#print axioms signed_sum
#print axioms split
#print axioms transcript
#print axioms unsigned_sum
#print axioms board_lower
#print axioms monochrome
#print axioms vote
#print axioms slot_bias
end FewFaces
