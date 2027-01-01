import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

/-! Scalar steps for the robust collective cover in scalar.md. -/
namespace Robust
open Finset

/-- One cap on all other labels pays every extension of its high pair. -/
theorem extension {I : Type*} (S W : Finset I) (d : I → ℝ)
    (incl : W ⊆ S) (c y : ℝ) (pairs : 0 ≤ y)
    (cap : ∑ i ∈ S, max 0 (d i) ≤ c) :
    0 ≤ c - ∑ i ∈ W, d i + y := by
  have upper : ∑ i ∈ W, d i ≤ ∑ i ∈ W, max 0 (d i) :=
    sum_le_sum fun i _ => le_max_right _ _
  have more : ∑ i ∈ W, max 0 (d i) ≤ ∑ i ∈ S, max 0 (d i) :=
    sum_le_sum_of_subset_of_nonneg incl fun _ _ _ => le_max_left _ _
  linarith

/-- Average the tuple tests after a lossy lower bound on the total. -/
theorem tuple (t m c l α : ℝ) (ha : 0 ≤ α) (small : 0 < 1-α)
    (low : (l-1)*c ≤ m) (avg : t+α*(m-t) ≤ c) :
    t ≤ c*((1-α*(l-1))/(1-α)) := by
  rw [← mul_div_assoc, le_div_iff₀ small]
  nlinarith [mul_le_mul_of_nonneg_left low ha]

/-- Reconstruct the sum after excluding the two compulsory indices. -/
theorem total (i j a b m y l : ℝ)
    (left : (l-1)*(1-i) ≤ a) (right : (l-1)*(1-j) ≤ b)
    (top : m ≤ l+1) (pos : 0 ≤ i+j) :
    l*(1-i-j)-3+2*y ≤ a+b-m+2*y := by
  linarith

/-- The additive error in the aggregate pair inequality. -/
theorem pair (x l y p : ℝ) (small : 0 < 1-2*x)
    (avg : x*(l*(1-p)-3+2*y) ≤ 1-p+y) :
    ((l*x-1)/(1-2*x))*(1-p)-3*x/(1-2*x) ≤ y := by
  rw [div_mul_eq_mul_div, ← sub_div, div_le_iff₀ small]
  linarith

/-- The one-high case includes zero residual mass and the empty data word. -/
theorem singleton (p t c F : ℝ) (hp : 13/10*p ≤ 5/100)
    (hc : 0 ≤ c) (top : c ≤ 35/100) (ht : 0 ≤ t)
    (pairs : 0 ≤ t^2-p*t)
    (paid : c-205/100*c*t+48/100*(t^2-p*t) ≤ F) :
    0 ≤ F := by
  have step : c*(1-21/10*t+13/10*t^2) ≤ F := by
    have le : 13/10*c ≤ 48/100 := by linarith
    have err : 13/10*p*t ≤ 5/100*t := mul_le_mul_of_nonneg_right hp ht
    nlinarith [mul_le_mul_of_nonneg_right le pairs, mul_le_mul_of_nonneg_left err hc]
  have pos : 0 ≤ 1-21/10*t+13/10*t^2 := by
    nlinarith [sq_nonneg (26*t-21)]
  exact (mul_nonneg hc pos).trans step

#print axioms extension
#print axioms tuple
#print axioms total
#print axioms pair
#print axioms singleton
end Robust
