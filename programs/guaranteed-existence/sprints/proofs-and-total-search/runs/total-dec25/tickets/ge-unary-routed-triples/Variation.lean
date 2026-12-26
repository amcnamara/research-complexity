import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace RoutedVariation
open Finset

-- At the terminal u ≤ n, the inverse subset correction cancels one
-- of the falling products from the change of slice normalization.
theorem terminalCancel (U N U' N' : ℝ) (hu : 0 < U) (hn : 0 < N)
    (hn' : 0 < N') : (N/U) * ((U*U')/(N*N')) = U'/N' := by
  field_simp
  ring

-- A Boolean mask can be attached to one class of alternating links.
-- Only the omitted part needs a positive square.
theorem maskedSquare {A : Type*} (s : Finset A) (w f I : A → ℝ)
    (hI : ∀ x ∈ s, I x * I x = I x)
    (positive : 0 ≤ ∑ x ∈ s, w x * ((1-I x)*f x)^2) :
    ∑ x ∈ s, w x * (I x * f x)^2 ≤ ∑ x ∈ s, w x * (f x)^2 := by
  rw [← sub_nonneg, ← sum_sub_distrib]
  refine positive.trans_eq ?_
  apply sum_congr rfl
  intro x hx
  have hi : I x ^ 2 = I x := by rw [sq, hI x hx]
  rw [mul_pow, mul_pow, sub_sq, hi]
  ring

-- Tensor-product variation for two finite observation alphabets.
theorem productVariation {I J : Type*} (s : Finset I) (t : Finset J)
    (a : I → ℝ) (b : J → ℝ) :
    (∑ i ∈ s, ∑ j ∈ t, |a i * b j|) =
      (∑ i ∈ s, |a i|) * ∑ j ∈ t, |b j| := by
  simp_rw [abs_mul, ← mul_sum, ← sum_mul]

-- The weights may have either sign. Apply to the cleared joint vector,
-- after folding the denominator ratios into w.
theorem vectors {I J : Type*} (s : Finset I) (t : Finset J)
    (w : I → ℝ) (v : I → J → ℝ) (bound : ℝ)
    (cell : ∀ i ∈ s, ∑ j ∈ t, |v i j| ≤ bound) :
    ∑ j ∈ t, |∑ i ∈ s, w i*v i j| ≤ (∑ i ∈ s, |w i|)*bound := by
  refine (sum_le_sum (fun j _ => abs_sum_le_sum_abs (fun i => w i*v i j) s)).trans ?_
  rw [sum_comm, sum_mul]
  apply sum_le_sum
  intro i hi
  simp_rw [abs_mul, ← mul_sum]
  exact mul_le_mul_of_nonneg_left (cell i hi) (abs_nonneg _)

#print axioms terminalCancel
#print axioms maskedSquare
#print axioms productVariation
#print axioms vectors
end RoutedVariation
