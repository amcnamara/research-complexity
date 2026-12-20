import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PhaseCheck
open Finset

/-- Circular first moment controls a bad set despite wraparound. -/
theorem tail {I : Type*} [Fintype I] (p c : I → ℝ)
    (bad : Finset I) (eps h : ℝ) (hp : ∀ i, 0 ≤ p i)
    (hc : ∀ i, c i ≤ 1) (hb : ∀ i ∈ bad, h ≤ 1-c i)
    (hn : ∑ i, p i = 1) (hm : ∑ i, p i*c i = (1-eps)^2) :
    (∑ i ∈ bad, p i)*h ≤ 2*eps := by
  calc
    _ ≤ ∑ i ∈ bad, p i * (1-c i) := by
      rw [sum_mul]
      exact sum_le_sum fun i hi => mul_le_mul_of_nonneg_left (hb i hi) (hp i)
    _ ≤ ∑ i, p i * (1-c i) := sum_le_sum_of_subset_of_nonneg (subset_univ _)
      (fun i _ _ => mul_nonneg (hp i) (sub_nonneg.mpr (hc i)))
    _ ≤ _ := by
      simp only [mul_sub, mul_one, sum_sub_distrib, hn, hm]
      linarith [sq_nonneg eps]

/-- A gap in the diagonal estimate leaves a positive amount for
    single-coordinate resets. -/
theorem row (g diag off : ℝ) (hg : 0 < g) (hs : g ≤ 1)
    (h : off + |diag-(2*g-g^2)| ≤ 3*g/50) : off < diag := by
  have e := le_abs_self (-(diag-(2*g-g^2)))
  rw [abs_neg] at e
  linarith [mul_le_mul_of_nonneg_left hs hg.le]

/-- Positive and negative off-diagonal entries use two distinct dyads. -/
theorem dyad (a x y : ℝ) :
    |a| * (x+(if 0 ≤ a then y else -y))^2 =
      |a| * x^2 + 2*a*x*y + |a| * y^2 := by
  by_cases h : 0 ≤ a
  · rw [if_pos h, abs_of_nonneg h]; ring
  · rw [if_neg h, abs_of_neg (lt_of_not_ge h)]; ring

#print axioms tail
#print axioms row
#print axioms dyad
end PhaseCheck
