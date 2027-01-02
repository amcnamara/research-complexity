import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! One positive correction for every cap. I indexes samples, with
multiplicity. X indexes words. The Boolean reconstruction formula and the
exact cap lemma are separate inputs from the review. -/
namespace CliqueCutReview
open Finset

variable {I X : Type*} [Fintype I] [Fintype X]

/-- The same nodes work for every slack that is at least one there.
The probability measure can in particular be the uniform word law. -/
theorem repair (nodes : I → X) (sign : X → I → ℝ) (f slack μ : X → ℝ)
    (bound : ∀ x i, (sign x i)^2 ≤ 1)
    (rebuild : ∀ x, f x = ∑ i, sign x i * f (nodes i))
    (margin : ∀ i, 1 ≤ slack (nodes i))
    (positive : ∀ x, 0 ≤ μ x) (unit : ∑ x, μ x = 1)
    (L η : ℝ) (he : 0 ≤ η)
    (relaxed : -η * (∑ x, μ x * (f x)^2) ≤ L) :
    0 ≤ L + η * Fintype.card I * (∑ i, slack (nodes i) * f (nodes i)^2) := by
  have upper (x : X) : f x ^ 2 ≤
      (Fintype.card I : ℝ) * ∑ i, slack (nodes i) * f (nodes i)^2 := by
    calc
      _ = (∑ i, sign x i * f (nodes i)) ^ 2 := congrArg (· ^ 2) (rebuild x)
      _ ≤ (∑ i, sign x i ^ 2) * ∑ i, f (nodes i)^2 :=
        sum_mul_sq_le_sq_mul_sq univ (sign x) (fun i => f (nodes i))
      _ ≤ _ := by
        apply mul_le_mul
        · simpa using sum_le_sum (s := univ) (fun i _ => bound x i)
        · exact sum_le_sum (fun i _ => le_mul_of_one_le_left (sq_nonneg _) (margin i))
        · exact sum_nonneg (fun i _ => sq_nonneg _)
        · exact Nat.cast_nonneg _
  have h := sum_le_sum (s := univ) (fun x _ => mul_le_mul_of_nonneg_left (upper x) (positive x))
  rw [← sum_mul, unit, one_mul] at h
  linarith [mul_le_mul_of_nonneg_left h he]

/-- Remove the correction after exact positivity is known. Only the
values of the tested loss at the nodes enter the budget. -/
theorem remove (g : I → ℝ) (η h C L δ : ℝ)
    (he : 0 ≤ η) (small : ∀ i, g i ≤ h)
    (price : (Fintype.card I : ℝ)^2 * h ≤ C) (budget : η * C ≤ δ/64)
    (certified : 0 ≤ L + η * Fintype.card I * (∑ i, g i)) :
    -δ/64 ≤ L := by
  have hsum := sum_le_sum (s := univ) (fun i _ => small i)
  rw [sum_const, card_univ, nsmul_eq_mul] at hsum
  have first := mul_le_mul_of_nonneg_left hsum (mul_nonneg he (Nat.cast_nonneg (Fintype.card I)))
  linarith [mul_le_mul_of_nonneg_left price he]

#print axioms repair
#print axioms remove

end CliqueCutReview
