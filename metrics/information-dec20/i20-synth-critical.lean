import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/-! The excess over target density is charged using unused mass.
The probability and independence identities are inputs. -/
namespace CriticalDensity
open Finset

theorem envelope (x μ t : ℝ) :
    4 * t * (x - min x 1) ≤
    (x-μ)^2 + 2*(μ-1+t)*(x-μ) + (μ-1+t)^2 := by
  rcases le_total x 1 with h | h
  · rw [min_eq_left h, sub_self, mul_zero]
    nlinarith [sq_nonneg (x-1+t)]
  · rw [min_eq_right h]
    nlinarith [sq_nonneg (x-1-t)]

theorem retained {ι : Type*} (S : Finset ι) (p x : ι → ℝ) (μ v t : ℝ)
    (hp : ∀ i ∈ S, 0 ≤ p i) (ht : 0 < t)
    (mass : ∑ i ∈ S, p i = 1)
    (mean : ∑ i ∈ S, p i * x i = μ)
    (variance : ∑ i ∈ S, p i * (x i - μ)^2 ≤ v) :
    1 - ∑ i ∈ S, p i * min (x i) 1 ≤
      1 - μ + (v + (μ-1+t)^2) / (4 * t) := by
  have aux := sum_le_sum (s := S) (fun i hi =>
    mul_le_mul_of_nonneg_left (envelope (x i) μ t) (hp i hi))
  simp only [mul_add (p _), mul_left_comm (p _) (4 * t),
    mul_left_comm (p _) (2*(μ-1+t)), ← mul_sum, mul_sub (p _),
    sum_sub_distrib, sum_add_distrib, ← sum_mul, mean, mass, one_mul,
    sub_self, mul_zero, add_zero] at aux
  have pos : 0 < 4 * t := by linarith
  rw [← sub_le_iff_le_add', le_div_iff₀ pos]
  linarith

theorem optimized (μ v t : ℝ) (ht : 0 < t) (hsq : t^2 = v + (1-μ)^2) :
    1 - μ + (v + (μ-1+t)^2) / (4 * t) = (1 - μ + t)/2 := by
  have pos : 0 < 4 * t := by linarith
  rw [← eq_sub_iff_add_eq', div_eq_iff pos.ne']
  linarith

theorem threshold (e μ v p : ℝ) (he : 0 < e) (loss : e ≤ 1-μ)
    (smoothed : 1-μ ≤ e+4*p) (hv : 0 ≤ v) (bound : v ≤ 4*p/3) :
    1 - μ + v / (4 * (1-μ)) ≤ e + (4 + 1/(3*e))*p := by
  have dom : v / (4 * (1-μ)) ≤ 1/(3*e)*p := by
    calc
      _ ≤ v / (4 * e) := div_le_div_of_nonneg_left hv (by linarith) (by linarith)
      _ ≤ 1/(3*e)*p := by
        have pos : 0 < 3*e := by linarith
        have pos' : 0 < 4*e := by linarith
        rw [div_mul_eq_mul_div, div_le_div_iff₀ pos' pos]
        nlinarith [mul_le_mul_of_nonneg_right bound he.le]
  linarith

#print axioms envelope
#print axioms optimized
#print axioms retained
#print axioms threshold
end CriticalDensity
