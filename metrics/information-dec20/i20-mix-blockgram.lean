import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Finset
namespace BlockGram

/-- Twice the vertex covariance trace using the regular simplex edge lengths. -/
theorem dispersion {I : Type*} [Fintype I] [DecidableEq I] (p : I → ℝ)
    (d : I → I → ℝ) (q : ℝ) (mass : ∑ i, p i = 1)
    (edge : ∀ i j, d i j = 2*q*(1 - if i = j then 1 else 0)) :
    (∑ i, ∑ j, p i * p j * d i j) = 2*q*(1 - ∑ i, p i^2) := by
  have each (i : I) : (∑ j, p i * p j * d i j) = 2*q*(p i-p i^2) := by
    calc
      _ = ∑ j, 2*q*(p i * p j - if i = j then p i * p j else 0) := by
        refine sum_congr rfl fun j _ => ?_
        rw [edge]
        split <;> ring
      _ = _ := by
        rw [← mul_sum, sum_sub_distrib, ← mul_sum, mass]
        simp [sq]
  simp_rw [each]
  rw [← mul_sum, sum_sub_distrib, mass]

/-- Price recovery when the comparison walk leaves a small dispersion. -/
theorem recover (initial terminal price spread q err : ℝ)
    (h0 : (1-err)*price ≤ initial)
    (h1 : terminal ≤ q*spread) :
    (1-err)*price-q*spread ≤ initial-terminal := by linarith

/-- Local signed shift on a low-price group forces a small group. -/
theorem charge (a t cost loss mass rem : ℝ)
    (ht : 0 ≤ t) (hm : 0 ≤ mass)
    (hcost : 4*cost*t ≤ a)
    (hloss : -a*mass ≤ loss)
    (test : t*a*mass + t/2*loss ≤ cost*t^2*mass + rem) :
    t*a*mass ≤ 4*rem := by
  nlinarith [mul_le_mul_of_nonneg_right hcost (mul_nonneg ht hm),
    mul_le_mul_of_nonneg_left hloss ht]

#print axioms dispersion
#print axioms recover
#print axioms charge
end BlockGram
