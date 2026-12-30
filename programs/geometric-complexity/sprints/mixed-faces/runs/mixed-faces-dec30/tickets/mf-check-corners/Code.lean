import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
open Finset Real

namespace CornerCheck
variable {X I K : Type} [Fintype X] [Fintype I] [Fintype K]

/-- A mass cap on each joint code forces a lower bound on the sum
    of expected costs whenever individual exponential weights sum to ≤ 1.
    There is no independence premise on the encoded coordinates. -/
theorem code [DecidableEq I] [DecidableEq K]
    (p : X → ℝ) (prob : ∀ x, 0 ≤ p x) (mass : ∑ x, p x = 1)
    (word : X → I → K) (cost : I → K → ℝ) (d : ℝ)
    (small : ∀ u, (∑ x, if word x = u then p x else 0) ≤ exp (-d))
    (valid : ∀ i, ∑ k, exp (-(cost i k)) ≤ 1) :
    d ≤ ∑ i, ∑ x, p x * cost i (word x i) := by
  let C := fun u : I → K => ∑ i, cost i (u i)
  have norm : (∑ u : I → K, exp (-C u)) ≤ 1 := by
    simp only [C, ← Finset.sum_neg_distrib, Real.exp_sum]
    rw [← Fintype.prod_sum (fun i k => exp (-(cost i k)))]
    exact Finset.prod_le_one (fun i _ => sum_nonneg fun k _ => exp_nonneg _) (fun i _ => valid i)
  have aux : (∑ x, p x * exp (d - C (word x))) ≤ 1 := by
    calc
      _ = ∑ u : I → K, (∑ x, if word x = u then p x else 0) * exp (d - C u) := by
        simp_rw [Finset.sum_mul, ite_mul, zero_mul]
        rw [sum_comm (s := (univ : Finset (I → K)))]
        simp
      _ ≤ ∑ u : I → K, exp (-C u) := by
        apply sum_le_sum
        intro u _
        refine (mul_le_mul_of_nonneg_right (small u) (exp_nonneg _)).trans ?_
        rw [← exp_add, show -d + (d - C u) = -C u by ring]
      _ ≤ 1 := norm
  have tangent : ∑ x, p x * (d - C (word x) + 1) ≤ 1 :=
    (sum_le_sum fun x _ => mul_le_mul_of_nonneg_left (Real.add_one_le_exp _) (prob x)).trans aux
  simp only [mul_add, mul_sub, mul_one, sum_add_distrib, sum_sub_distrib, ← sum_mul, mass,
    one_mul] at tangent
  rw [sum_comm]
  simp_rw [← Finset.mul_sum]
  change d ≤ ∑ x, p x * C (word x)
  linarith

/-- Nearest integer rounding, including ties. -/
theorem roundFourth (x : ℝ) (k : ℤ) (near : |x - k| ≤ 1/2) :
    |(k:ℝ)| ≤ 16*x^4 := by
  by_cases hk : k = 0
  · simp only [hk, Int.cast_zero, abs_zero]
    positivity
  have one : (1:ℝ) ≤ |(k:ℝ)| := by
    have h : 1 ≤ |k| := by
      have : 0 < |k| := abs_pos.mpr hk
      omega
    exact_mod_cast h
  have step : |(k:ℝ)| ≤ 2 * |x| := by
    have h := abs_add_le x (-(x-k))
    rw [show x + -(x - k) = k by ring, abs_neg] at h
    linarith
  calc
    _ ≤ |(k:ℝ)|^4 := by simpa using pow_le_pow_right₀ one (show 1 ≤ 4 by decide)
    _ ≤ (2 * |x|)^4 := pow_le_pow_left₀ (abs_nonneg _) step _
    _ = _ := by rw [mul_pow, Even.pow_abs (by decide : Even 4)]; ring

/-- Cost for one integer symbol with t = variance of the unrounded
    linear form. The caller supplies the fourth moment bound. -/
theorem roundedCost (p : X → ℝ) (prob : ∀ x, 0 ≤ p x) (mass : ∑ x, p x = 1)
    (form : X → ℝ) (key : X → ℤ) (t : ℝ) (ht : 0 < t)
    (near : ∀ x, |form x - key x| ≤ 1/2)
    (moment : ∑ x, p x * form x ^ 4 ≤ 3*t^2) :
    ∑ x, p x * (8*t + |(key x:ℝ)| / (4*t)) ≤ 20*t := by
  have h : (∑ x, p x * |(key x:ℝ)|) ≤ 48*t^2 := by
    refine (sum_le_sum fun x _ => mul_le_mul_of_nonneg_left
      (roundFourth (form x) (key x) (near x)) (prob x)).trans ?_
    simp_rw [mul_left_comm (p _) 16, ← Finset.mul_sum]
    linarith
  simp_rw [mul_add, ← mul_div_assoc, sum_add_distrib, div_eq_mul_inv]
  rw [← sum_mul, mass, one_mul, ← sum_mul, ← div_eq_mul_inv]
  have z : (∑ x, p x * |(key x:ℝ)|) / (4*t) ≤ 12*t :=
    (div_le_iff₀ (by positivity)).mpr (by linarith)
  linarith

#print axioms code
#print axioms roundedCost
end CornerCheck
