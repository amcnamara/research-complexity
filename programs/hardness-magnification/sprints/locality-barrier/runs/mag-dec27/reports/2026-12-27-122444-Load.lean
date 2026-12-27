import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators

/- A single fixed menu choice and heavy-label record.
   The information and occurrence estimates enter as hypotheses. -/
namespace ReaderLoad
open Finset
variable {P I : Type*} [Fintype P] [Fintype I]

theorem aggregate (len v : P → ℝ) (hit : P → I → ℝ) (d : I → ℝ) (M : ℝ)
    (hl : ∀ p, 0 ≤ len p) (hd : ∀ i, 0 ≤ d i)
    (cost : ∀ p, (v p)^2 ≤ ∑ i, hit p i * d i)
    (load : ∀ i, ∑ p, len p * hit p i ≤ M) :
    (∑ p, len p * v p)^2 ≤ (∑ p, len p) * (M * ∑ i, d i) := by
  have h : ∑ p, len p * (v p)^2 ≤ M * ∑ i, d i := by
    calc
      _ ≤ ∑ p, len p * (∑ i, hit p i * d i) :=
        sum_le_sum fun p _ => mul_le_mul_of_nonneg_left (cost p) (hl p)
      _ = ∑ i, (∑ p, len p * hit p i) * d i := by
        simp only [mul_sum, sum_mul, mul_assoc]
        exact sum_comm
      _ ≤ _ := by
        rw [mul_sum]
        exact sum_le_sum fun i _ => mul_le_mul_of_nonneg_right (load i) (hd i)
  refine le_trans ?_ (mul_le_mul_of_nonneg_left h (sum_nonneg fun p _ => hl p))
  exact sum_sq_le_sum_mul_sum_of_sq_eq_mul univ (f := len)
    (g := fun p => len p * (v p)^2) (r := fun p => len p * v p)
    (fun p _ => hl p) (fun p _ => mul_nonneg (hl p) (sq_nonneg _))
    (fun p _ => by rw [mul_pow, pow_two (len p), mul_assoc])

#print axioms aggregate
end ReaderLoad
