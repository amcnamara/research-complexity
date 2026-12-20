import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

open Finset
namespace DirectedMix

/-- Two Cauchy inequalities. x² is the likelihood square root, t² is
the error penalty, and a,b are the two roots of the individual masses. -/
theorem fourth {I : Type*} [Fintype I] (a b x t : I → ℝ)
    (root : ∀ i, x i ^ 2 = a i * b i)
    (positive : ∀ i, 0 < t i) :
    (∑ i, a i * b i)^4 ≤
    (∑ i, a i * b i * t i ^ 2)^2 *
    ((∑ i, (a i / t i ^ 2)^2) * ∑ i, b i ^ 2) := by
  have first := sum_mul_sq_le_sq_mul_sq univ (fun i => x i * t i)
    (fun i => x i / t i)
  have second := sum_mul_sq_le_sq_mul_sq univ (fun i => a i / t i ^ 2) b
  have one (i : I) : x i * t i * (x i / t i) = a i * b i := by
    have h := (positive i).ne'
    rw [← root]
    field_simp
    ring
  have two (i : I) : (x i / t i)^2 = a i / t i ^ 2 * b i := by
    rw [div_pow, root, div_mul_eq_mul_div]
  simp only [one, mul_pow, root, two] at first
  rw [show 4 = 2*2 by decide, pow_mul]
  refine (pow_le_pow_left₀ (sq_nonneg _) first 2).trans ?_
  rw [mul_pow]
  exact mul_le_mul_of_nonneg_left second (sq_nonneg _)

/-- An erroneous nearest-row decision incurs a squared difference penalty. -/
theorem miss (p q r : ℝ) (h : (q-r)^2 ≤ (q-p)^2) :
    (p-r)^2 ≤ 4 * (p-q)^2 := by
  nlinarith [sq_nonneg (p+r-2*q)]

#print axioms fourth
#print axioms miss
end DirectedMix
