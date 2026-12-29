import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Compare choosing one edit with choosing the empty edit. The sample
in each coordinate includes its base row and its uniform edit. -/
namespace SupportCheck
open Finset

/-- The two marked events can overlap, including when the maximizer is empty. -/
theorem local_moments {A : Type*} [Fintype A] (p u v : A → ℝ) (R : ℝ)
    (mass : ∀ a, 0 ≤ p a) (hu : ∀ a, u a = 0 ∨ u a = 1)
    (hv : ∀ a, v a = 0 ∨ v a = 1)
    (U : R * (∑ a, p a * u a) = 1) (V : R * (∑ a, p a * v a) = 1) :
    (∑ a, p a * (R * (u a - v a))) = 0 ∧
    (∑ a, p a * (R * (u a - v a))^2) ≤ 2 * R := by
  constructor
  · calc
      _ = R * (∑ a, p a * u a) - R * (∑ a, p a * v a) := by
        rw [mul_sum, mul_sum, ← sum_sub_distrib]
        exact sum_congr rfl fun _ _ => by ring
      _ = 0 := by rw [U, V, sub_self]
  · calc
      _ ≤ ∑ a, (R * (R * (p a * u a)) + R * (R * (p a * v a))) := by
        apply sum_le_sum
        intro a _
        have h := mul_nonneg (mass a) (sq_nonneg R)
        rcases hu a with h₁|h₁ <;> rcases hv a with h₂|h₂ <;>
          rw [h₁,h₂] <;> nlinarith
      _ = 2 * R := by
        rw [sum_add_distrib, ← mul_sum, ← mul_sum, U, ← mul_sum, ← mul_sum, V]
        ring

variable {ι : Type*} [Fintype ι] [DecidableEq ι] {A : ι → Type*} [∀ i, Fintype (A i)]

/-- Two distinct centered terms have zero product mean. A repeated index
gives exactly its own second moment, including for unequal coordinate laws. -/
theorem pair (p d : ∀ i, A i → ℝ) (prob : ∀ i, ∑ a, p i a = 1)
    (zero : ∀ i, ∑ a, p i a * d i a = 0) (i j : ι) :
    (∑ x : (∀ i, A i), (∏ k, p k (x k)) * d i (x i) * d j (x j)) =
      if i = j then ∑ a, p i a * (d i a)^2 else 0 := by
  let one (i k : ι) (a : A k) := if k = i then d k a else 1
  have single (i : ι) (x : (∀ i, A i)) : ∏ k, one i k (x k) = d i (x i) := by
    rw [prod_eq_single i]
    · simp [one]
    · exact fun k _ h => if_neg h
    · simp
  calc
    _ = ∏ k, ∑ a, p k a * one i k a * one j k a := by
      rw [Fintype.prod_sum]
      apply sum_congr rfl
      intro x _
      rw [prod_mul_distrib, prod_mul_distrib, single, single]
    _ = _ := by
      split
      next h =>
        subst j
        rw [prod_eq_single i]
        · exact sum_congr rfl fun a _ => by simp [one]; ring
        · exact fun k _ h => by simp [one, h, prob]
        · simp
      next h =>
        apply prod_eq_zero (mem_univ i)
        simp [one, h, zero]

/-- Independent local edit contrasts tested by a single global rejection bit.
There are no conditional orthogonality assumptions. -/
theorem contrast (p d : ∀ i, A i → ℝ) (R : ι → ℝ)
    (mass : ∀ i a, 0 ≤ p i a) (prob : ∀ i, ∑ a, p i a = 1)
    (zero : ∀ i, ∑ a, p i a * d i a = 0)
    (cost : ∀ i, ∑ a, p i a * (d i a)^2 ≤ 2 * R i)
    (g : (∀ i, A i) → ℝ) (bit : ∀ x, g x = 0 ∨ g x = 1) :
    (∑ x : (∀ i, A i), (∏ k, p k (x k)) * (∑ i, d i (x i)) * (g x - 1/2))^2 ≤
      (∑ i, R i) / 2 := by
  let P (x : (∀ i, A i)) := ∏ k, p k (x k)
  let D (x : (∀ i, A i)) := ∑ i, d i (x i)
  have pos (x : (∀ i, A i)) : 0 ≤ P x := prod_nonneg fun i _ => mass i _
  have total : ∑ x : (∀ i, A i), P x = 1 := by
    simp only [P, ← Fintype.prod_sum p, prob, prod_const_one]
  have cross (i : ι) :
      ∑ x : (∀ i, A i), P x * d i (x i) * D x = ∑ a, p i a * (d i a)^2 := by
    simp only [D, mul_sum]
    rw [sum_comm]
    simp [P, pair p d prob zero]
  have sq : ∑ x : (∀ i, A i), P x * (D x)^2 ≤ 2 * ∑ i, R i := by
    calc
      _ = ∑ i, ∑ x : (∀ i, A i), P x * d i (x i) * D x := by
        rw [sum_comm]
        exact sum_congr rfl fun x _ => by rw [← sum_mul, ← mul_sum, sq, ← mul_assoc]
      _ ≤ _ := by
        rw [mul_sum]
        exact sum_le_sum fun i _ => (cross i).trans_le (cost i)
  have price : ∑ x : (∀ i, A i), P x * (g x - 1/2)^2 = 1/4 := by
    calc
      _ = (∑ x : (∀ i, A i), P x) * (1/4) := by
        rw [sum_mul]
        exact sum_congr rfl fun x _ => by rcases bit x with h|h <;> rw [h] <;> ring
      _ = _ := by rw [total, one_mul]
  have cs := sum_sq_le_sum_mul_sum_of_sq_eq_mul univ
    (f := fun x : (∀ i, A i) => P x * (D x)^2)
    (g := fun x : (∀ i, A i) => P x * (g x - 1/2)^2)
    (r := fun x : (∀ i, A i) => P x * D x * (g x - 1/2))
    (fun x _ => mul_nonneg (pos x) (sq_nonneg _))
    (fun x _ => mul_nonneg (pos x) (sq_nonneg _))
    (fun x _ => by ring)
  rw [price] at cs
  exact cs.trans (by linarith)

#print axioms local_moments
#print axioms pair
#print axioms contrast
end SupportCheck
