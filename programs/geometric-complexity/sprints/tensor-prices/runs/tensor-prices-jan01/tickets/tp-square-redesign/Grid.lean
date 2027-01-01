import Mathlib.Algebra.Polynomial.Roots
import Mathlib.Algebra.Polynomial.BigOperators
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Grids
open Polynomial Finset

/-- One coordinate at a time, the grid controls the identity polynomial. -/
theorem grid (p : ℝ[X]) (s : Finset ℝ) (h : ∀ t ∈ s, eval t p = 0)
    (d : ℕ) (bound : p.natDegree ≤ 2*d) (room : 2*d < s.card) : p = 0 :=
  eq_zero_of_natDegree_lt_card_of_eval_eq_zero' p s h (bound.trans_lt room)

/-- In a sum of real squares of degree less than twice the putative
amplitude degree, every amplitude loses its top coefficient. -/
theorem leading {ι : Type} (s : Finset ι) (p : ι → ℝ[X]) (d : ℕ)
    (bound : ∀ j ∈ s, (p j).natDegree ≤ d)
    (small : (∑ j ∈ s, p j * p j).natDegree < d+d) :
    ∀ j ∈ s, (p j).coeff d = 0 := by
  have h := coeff_eq_zero_of_natDegree_lt small
  rw [finset_sum_coeff] at h
  have hn (j : ι) (hj : j ∈ s) : ((p j) * (p j)).coeff (d+d) = (p j).coeff d ^ 2 := by
    rw [coeff_mul_add_eq_of_natDegree_le (bound j hj) (bound j hj), pow_two]
  rw [sum_congr rfl hn] at h
  intro j hj
  have z := (sum_eq_zero_iff_of_nonneg (fun i _ => sq_nonneg ((p i).coeff d))).mp h j hj
  exact sq_eq_zero_iff.mp z

/-- The reserve for 1 + δ u can use just the ordinary features 1,u. -/
theorem reserve (δ u R : ℝ) :
    (1 + δ*u/2)^2 - R*(δ*u/2)^2 =
    (1 - (R-1)*δ^2/4) + δ*u + ((R-1)*δ^2/4)*(1-u^2) := by ring

/-- A missing monomial on bits can be charged by disjoint first failures. -/
theorem first_failure (x y : ℝ) : 1 - x*y = (1-x) + x*(1-y) := by ring

/-- The rank-two factors in a stage of the short list. -/
theorem join (a b c d : ℝ) :
    (a*c-b*d)^2 + (a*d+b*c)^2 = (a^2+b^2)*(c^2+d^2) := by ring

#print axioms grid
#print axioms leading
#print axioms reserve
#print axioms first_failure
#print axioms join
end Grids
