import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

/-! Local checks for conditional counts and payments at successive calibrated faces. -/
namespace SelectorOrders
open Finset
variable {α : Type}

/-- A first-crossing event is partitioned into disjoint prefix cylinders. The
mass-times-threshold estimate uses the conditional sum on each cylinder. -/
theorem crossingMass (s : Finset α) (mass total : α → ℝ) (u e : ℝ)
    (cross : ∀ a ∈ s, mass a * u ≤ total a)
    (budget : ∑ a ∈ s, total a ≤ e) :
    (∑ a ∈ s, mass a) * u ≤ e := by
  rw [Finset.sum_mul]
  exact le_trans (sum_le_sum cross) budget

/-- Expected count on the opposite half of the prefix. -/
theorem splitCount (s : Finset α) (parent opp matchCount : α → ℝ)
    (split : ∀ j ∈ s, opp j + matchCount j = 2 * parent j) :
    (∑ j ∈ s, opp j) + (∑ j ∈ s, matchCount j) = 2 * ∑ j ∈ s, parent j := by
  rw [← sum_add_distrib, mul_sum]
  exact sum_congr rfl split

/-- Upper and lower envelope tests at one scale, including ties. -/
theorem scale (r H M O upper lower : ℝ) (mn : 0 ≤ M)
    (split : O + M = 2 * H) (hi : H ≤ upper) (lo : lower ≤ M)
    (parent : upper ≤ 6 * r) (child : r / 4 ≤ lower) :
    O ≤ 48 * M := by linarith

/-- Nonnegative combinations of upper sets, including a constant part. -/
theorem mixCuts (s : Finset α) (w O M : α → ℝ) (z : ℝ)
    (pos : ∀ j ∈ s, 0 ≤ w j) (total : ∑ j ∈ s, w j ≤ 1)
    (zn : 0 ≤ z) (bound : ∀ j ∈ s, O j ≤ 48 * M j + z) :
    ∑ j ∈ s, w j * O j ≤ 48 * (∑ j ∈ s, w j * M j) + z := by
  calc
    _ ≤ ∑ j ∈ s, w j * (48 * M j + z) := by
      exact sum_le_sum fun j h => mul_le_mul_of_nonneg_left (bound j h) (pos j h)
    _ = 48 * (∑ j ∈ s, w j * M j) + (∑ j ∈ s, w j) * z := by
      simp only [mul_add, sum_add_distrib, mul_sum, sum_mul]
      exact congrArg (· + ∑ j ∈ s, w j * z) (sum_congr rfl fun j _ => mul_left_comm _ _ _)
    _ ≤ _ := by linarith [mul_le_mul_of_nonneg_right total zn]

/-- Moving the negative point at a fixed word changes both marginal totals equally.
The mixed finite difference vanishes even for a nonoptimal reference. -/
theorem mixed (a b c d x y s t : ℝ)
    (a₀ : a = x + s) (b₀ : b = y + s)
    (c₀ : c = x + t) (d₀ : d = y + t) :
    (a - c) - (b - d) = 0 := by linarith

/-- Compare the actual payment at a loss with that at its zero companion.
After scaling, b and d are the two reference entries. -/
theorem oscillation (a b c d v delta : ℝ)
    (zero : c = 0) (cap : a ≤ 1) (nonneg : 0 ≤ v) (dn : 0 ≤ delta)
    (reference : b - d ≤ v) (change : (a-b) - (c-d) ≤ delta) :
    a ≤ min 1 v + min 1 delta := by
  rcases le_total v 1 with hv | hv <;>
    rcases le_total delta 1 with hd | hd
  · rw [min_eq_right hv, min_eq_right hd]; linarith
  · rw [min_eq_right hv, min_eq_left hd]; linarith
  · rw [min_eq_left hv, min_eq_right hd]; linarith
  · rw [min_eq_left hv, min_eq_left hd]; linarith

/-- Charge only an actual payment, never an arbitrarily large clipped error sum. -/
theorem rowCharge (p o m errOpp errMatch z : ℝ) (zn : 0 ≤ z)
    (lose : p ≤ o + errOpp) (win : m ≤ errMatch) (score : o ≤ 48 * m + z) :
    p ≤ min p (errOpp + 48 * errMatch) + z := by
  rcases le_total p (errOpp + 48 * errMatch) with h | h
  · rw [min_eq_left h]; linarith
  · rw [min_eq_right h]; linarith

theorem totalCharge (s : Finset α) (p cost z : α → ℝ) (n : ℝ)
    (pay : ∑ i ∈ s, p i = n)
    (row : ∀ i ∈ s, p i ≤ cost i + z i) :
    n ≤ (∑ i ∈ s, cost i) + ∑ i ∈ s, z i := by
  rw [← pay, ← sum_add_distrib]
  exact sum_le_sum row

#print axioms crossingMass
#print axioms splitCount
#print axioms scale
#print axioms mixCuts
#print axioms mixed
#print axioms oscillation
#print axioms rowCharge
#print axioms totalCharge
end SelectorOrders
