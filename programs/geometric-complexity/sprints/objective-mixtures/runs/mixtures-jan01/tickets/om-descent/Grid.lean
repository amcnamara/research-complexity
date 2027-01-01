import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

namespace MixtureGrid
open Finset

/-- The square difference uses only w and w*A as row functions. -/
theorem squareTerm (w z A C : ℝ) :
    w*A^2 - z*C^2 = (w-z)*C^2 + (A-C)*(w*A+w*C) := by ring

/-- A nonpositive provisional value needs a signed correction only
    when the column has nonzero discrepancy. -/
theorem discrepancy (g R : ℝ) (consistent : R = 0 → 0 ≤ g) :
    (min g 0 / R) * R = min g 0 := by
  by_cases h : R = 0
  · rw [min_eq_right (consistent h), zero_div, zero_mul]
  · exact div_mul_cancel₀ _ h

/-- Equation (6), with H, G and h in units divided by N. -/
theorem repair {I : Type} [Fintype I] (d h c : I → ℝ) (H G R K : ℝ)
    (trueLoss : ∑ i, d i*h i = H-G)
    (test : ∑ i, d i*c i = -R)
    (consistent : R = 0 → 0 ≤ G) :
    H + K * ∑ i, |d i| =
      max G 0 + ∑ i, (K*|d i| + d i * (h i - (min G 0 / R)*c i)) := by
  have shift : ∑ i, d i*((min G 0 / R)*c i) = -min G 0 := by
    calc
      _ = (min G 0 / R) * ∑ i, d i*c i := by
        rw [mul_sum]
        refine sum_congr rfl ?_
        intro i _
        ring
      _ = _ := by rw [test, mul_neg, discrepancy G R consistent]
  simp_rw [mul_sub]
  rw [sum_add_distrib, sum_sub_distrib, ← mul_sum, trueLoss, shift]
  have hsum : min G 0 + max G 0 = G := by
    rcases le_total G 0 with hn | hp
    · rw [min_eq_left hn, max_eq_right hn, add_zero]
    · rw [min_eq_right hp, max_eq_left hp, zero_add]
  linarith

/-- Explicit four nonnegative products at one directed mismatch. -/
theorem corner (x y a b c : ℝ) (hx : 0 ≤ x) (hx' : x ≤ 1)
    (hy : 0 ≤ y) (hy' : y ≤ 1) (h0 : 0 ≤ a) (h1 : 0 ≤ a+b)
    (h2 : 0 ≤ a+c) (h3 : 0 ≤ a+b+c) :
    let u := (1-x)*(1-y)
    let v := x*(1-y)
    let w := (1-x)*y
    let z := x*y
    0 ≤ u ∧ 0 ≤ v ∧ 0 ≤ w ∧ 0 ≤ z ∧
      0 ≤ u*a ∧ 0 ≤ v*(a+b) ∧ 0 ≤ w*(a+c) ∧ 0 ≤ z*(a+b+c) ∧
      (a+b*x+c*y = u*a + v*(a+b) + w*(a+c) + z*(a+b+c)) := by
  have nx := sub_nonneg.mpr hx'
  have ny := sub_nonneg.mpr hy'
  dsimp
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  all_goals first | positivity | ring

#print axioms squareTerm
#print axioms discrepancy
#print axioms repair
#print axioms corner
end MixtureGrid
