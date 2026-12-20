import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace BiasCheck
open Finset

/-- a t averages the score after t monotone reveal differences,
    b t at one further unit translation. -/
theorem average (s : ℕ) (rho : ℝ) (a b : ℕ → ℝ)
    (h : ∀ t, a (t+1) = (1-rho)*a t + rho*b t) :
    rho*((∑ t ∈ range s, b t) - (∑ t ∈ range s, a t)) = a s - a 0 := by
  rw [← sum_sub_distrib, mul_sum]
  calc
    _ = ∑ t ∈ range s, (a (t+1) - a t) := by
      apply sum_congr rfl
      intro i _
      rw [h i]
      ring
    _ = _ := sum_range_sub a s

/-- Squared drift of two independent redraws, with their common
    exterior held fixed. -/
theorem redraw {I : Type*} [Fintype I] (p x : I → ℝ)
    (hn : ∑ i, p i = 1) :
    ∑ i, ∑ j, p i * p j * (x i - x j)^2 =
      2*((∑ i, p i * x i^2)-(∑ i, p i * x i)^2) := by
  have eq (i j : I) : p i * p j * (x i - x j)^2 =
      (p i*x i^2)*p j + p i*(p j*x j^2) - (2*(p i*x i))*(p j*x j) := by ring
  simp only [eq, sum_sub_distrib, sum_add_distrib, ← mul_sum, ← sum_mul, hn]
  ring

/-- The conditional pivot row sums to one for either exterior parity. -/
theorem pivot (p r a : ℝ) (h : (1-p)*r = p) :
    (1-p)*(1-r*a) + p*(1+a) = 1 := by
  linarith [congrArg (fun z : ℝ => z*a) h]

#print axioms average
#print axioms redraw
#print axioms pivot
end BiasCheck
