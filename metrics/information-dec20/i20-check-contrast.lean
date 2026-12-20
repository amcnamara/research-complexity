import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

/-! Move from maskwise bounds on each section to a single weighted
affinity bound, including zero summands. Scores include the constant c. -/
namespace ContrastReview
open Finset Real
variable {S X : Type*} [Fintype S] [Fintype X]

lemma tangent (a b : ℝ) : exp b + exp b*(a-b) ≤ exp a := by
  have h := mul_le_mul_of_nonneg_left (Real.add_one_le_exp (a-b)) (exp_pos b).le
  rw [← exp_add, add_sub_cancel] at h
  linarith only [h]

theorem transfer (w : S → ℝ) (hw : ∀ s, 0 ≤ w s) (norm : ∑ s, w s = 1)
    (m : X → ℝ) (hm : ∀ x, 0 ≤ m x)
    (a : S → X → ℝ) (b : X → ℝ) (C : ℝ)
    (score : ∀ x, b x ≤ ∑ s, w s * a s x)
    (cell : ∀ s, ∑ x, m x * exp (a s x) ≤ C) :
    ∑ x, m x * exp (b x) ≤ C := by
  have point (x : X) : m x * exp (b x) ≤ ∑ s, w s * (m x * exp (a s x)) := by
    have step (s : S) : w s * exp (b x) + exp (b x)*(w s*a s x-w s*b x)
        ≤ w s * exp (a s x) := by
      linarith only [mul_le_mul_of_nonneg_left (tangent (a s x) (b x)) (hw s)]
    have h := sum_le_sum (s := univ) (fun s _ => step s)
    rw [sum_add_distrib, ← sum_mul, ← mul_sum, sum_sub_distrib, ← sum_mul, norm,
      one_mul, one_mul] at h
    have z := mul_nonneg (exp_pos (b x)).le (sub_nonneg.mpr (score x))
    have bound := le_trans (le_add_of_nonneg_right z) h
    simp_rw [mul_left_comm (w _) (m x)]
    rw [← mul_sum]
    exact mul_le_mul_of_nonneg_left bound (hm x)
  have h := sum_le_sum (s := univ) (fun x _ => point x)
  rw [sum_comm] at h
  refine h.trans ?_
  simp_rw [← mul_sum]
  have hz := sum_le_sum (s := univ) fun s _ => mul_le_mul_of_nonneg_left (cell s) (hw s)
  rwa [← sum_mul, norm, one_mul] at hz

#print axioms transfer
end ContrastReview
