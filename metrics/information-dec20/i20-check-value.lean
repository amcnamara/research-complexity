import Mathlib.Data.Real.Sqrt
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Independent finite estimates for the reusable overlap exponent.
A sign test uses an arbitrarily selected set of coordinates. On the list
branch the hidden random index ranges over positions, even for repeats. -/
noncomputable section
namespace ListReview
open Finset Real
variable {E I J : Type} [Fintype E] [Fintype I] [Fintype J]

/-- A weighted first moment bound using only the second moment. -/
theorem budget (w : E → ℝ) (h z : E → ℝ) (K : ℝ)
    (hw : ∀ e, 0 ≤ w e) (mass : ∑ e, w e = 1)
    (hh : ∀ e, |h e| ≤ 1) (pos : 0 < K)
    (variance : ∑ e, w e * (z e)^2 ≤ K) :
    ∑ e, w e * (h e * z e) ≤ √K := by
  have atom (e : E) :
      2 * √K * (w e * (h e * z e)) ≤ w e * K + w e * (z e)^2 := by
    have h1 : (h e)^2 ≤ 1 := by nlinarith [(abs_le.mp (hh e)).1, (abs_le.mp (hh e)).2]
    have h2 := mul_le_mul_of_nonneg_left h1 pos.le
    have h3 := sq_nonneg (√K * h e - z e)
    rw [sub_sq, mul_pow, Real.sq_sqrt pos.le] at h3
    have h4 : 2 * √K * (h e * z e) ≤ K + (z e)^2 := by linarith
    linarith only [mul_le_mul_of_nonneg_left h4 (hw e)]
  have total := sum_le_sum (s := univ) fun e _ => atom e
  rw [← mul_sum, sum_add_distrib, ← sum_mul, mass] at total
  apply le_of_mul_le_mul_left _ (show 0 < 2 * √K by positivity)
  linarith only [total, variance, Real.sq_sqrt pos.le]

/-- A decoder distribution is fixed after seeing the ordered list.
Hit is the indicator for its output belonging to a word's support.
C can count every occurrence, even repeated letters in one word. -/
theorem posterior (r : I → ℝ) (hit : J → I → ℝ) (C : I → ℝ) (M : ℝ)
    (hr : ∀ i, 0 ≤ r i) (mass : ∑ i, r i = 1)
    (count : ∀ i, ∑ j, hit j i ≤ C i) (maximum : ∀ i, C i ≤ M) :
    ∑ j, ∑ i, r i * hit j i ≤ M := by
  rw [sum_comm]
  calc
    _ ≤ ∑ i, r i * M := by
      refine sum_le_sum fun i _ => ?_
      rw [← mul_sum]
      exact mul_le_mul_of_nonneg_left ((count i).trans (maximum i)) (hr i)
    _ = M := by rw [← sum_mul, mass, one_mul]

/-- Apply the support test to the simulated row after averaging its coins. -/
theorem support (q b : I → ℝ) (S : Finset I) [DecidableEq I]
    (δ : ℝ) (outside : ∑ i ∈ Sᶜ, b i ≤ δ) :
    ∑ i, min (q i) (b i) ≤ (∑ i ∈ S, q i) + δ := by
  rw [← sum_add_sum_compl S]
  exact add_le_add (sum_le_sum fun _ _ => min_le_left _ _)
    ((sum_le_sum fun _ _ => min_le_right _ _).trans outside)

#print axioms ListReview.budget
#print axioms ListReview.posterior
#print axioms ListReview.support
end ListReview
