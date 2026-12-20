import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace RobustCompiler
open Finset

/-- The offline anchor certificate pays for the actual anchor rows. -/
theorem anchor {ι : Type*} [Fintype ι] (a e : ι → ℝ) (d t : ℝ)
    (ht : 0 ≤ t) (h : ∀ i, |a i| * (e i + t) ≤ d + t) :
    d + ∑ i, |a i| * e i ≤ (Fintype.card ι + 1 : ℝ) * d + Fintype.card ι * t := by
  have each (i : ι) : |a i| * e i ≤ d + t := by
    nlinarith [h i, mul_nonneg (abs_nonneg (a i)) ht]
  have b := sum_le_sum (s := univ) (fun i _ => each i)
  rw [sum_const, card_univ, nsmul_eq_mul] at b
  linarith

/-- Convert proxy hull coverage into the actual priced mixture bound. -/
theorem transfer {ι : Type*} [Fintype ι] (a U C : ι → ℝ) (u c t d : ℝ)
    (tri : d ≤ u + t + ∑ i, a i * U i)
    (price : ∑ i, a i * (U i + C i) ≤ u + c + t) :
    d + ∑ i, a i * C i ≤ 2*u + c + 2*t := by
  simp only [mul_add, sum_add_distrib] at price
  linarith

/-- One backward layer. The future population cost is paid exactly once. -/
theorem layer (r t pop train cost proxy row err next : ℝ)
    (hr : 0 ≤ r)
    (g : pop ≤ train + 2*t)
    (h : train ≤ 2*proxy + cost + 2*t)
    (c : cost ≤ next + 7*t)
    (p : proxy ≤ (r+1)*row + (r+3)*t)
    (e : row ≤ 2*err + t) :
    pop ≤ next + 4*(r+1)*err + (4*r+19)*t := by
  linarith [mul_le_mul_of_nonneg_left e (show 0 ≤ r+1 by linarith)]

#print axioms anchor
#print axioms transfer
#print axioms layer
end RobustCompiler
