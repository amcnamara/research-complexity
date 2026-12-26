import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Algebra.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.GeomSum
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring

namespace Overlap
open Finset

variable {I J : Type} [Fintype I] [Fintype J]

/-- Inside coefficients are real. The outside factors need not commute. -/
theorem join {H : Type} [Ring H] [Algebra ℝ H]
    (a : I → ℝ) (b : I → H) (c : J → ℝ) (d : J → H) :
    (∑ i, a i • b i) * (∑ j, c j • d j) =
    ∑ p : I × J, (a p.1 * c p.2) • (b p.1 * d p.2) := by
  rw [Fintype.sum_prod_type, sum_mul]
  refine sum_congr rfl fun i _ => ?_
  rw [mul_sum]
  exact sum_congr rfl fun j _ => by rw [smul_mul_assoc, mul_smul_comm, mul_smul]

theorem powers (x : ℝ) (h : ℕ) :
    (∑ i ∈ range h, (x^i)^2) * (1-x^2) = 1-x^(2*h) := by
  simp_rw [← pow_mul, mul_comm _ (2 : ℕ), pow_mul]
  exact geom_sum_mul_neg (x^2) h

theorem paired (u : I → ℝ) (v : J → ℝ) (x : ℝ)
    (hu : ∑ i, (u i)^2 = 1+x) (hv : ∑ j, (v j)^2 = 1-x) :
    (∑ i, ∑ j, (u i * v j)^2) = 1-x^2 := by
  rw [show 1-x^2 = (1+x)*(1-x) by ring, ← hu, ← hv]
  simp only [mul_pow, sum_mul, mul_sum]
  rw [sum_comm]

/-- One exceptional certificate. Nonnegative coefficients require
    0 ≤ a, 0 ≤ b and a+b ≤ 1. -/
theorem correction (x a r b : ℝ) (h : ℕ) (hb : b = (r-1)*a^(2*h)) :
    (1-a-b) + a*(1+x) + b*((∑ i ∈ range h, (x^i)^2) * (1-x^2)) =
      1 + a*x + (a*x)^(2*h) - r*(a*x)^(2*h) := by
  rw [powers, hb, mul_pow]
  ring

#print axioms join
#print axioms powers
#print axioms paired
#print axioms correction
end Overlap
