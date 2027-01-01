import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace GroupedPolygons
open Finset

/-- The parabola support loss at integral labels. -/
theorem price (u v : ℝ) : u^2 - (2*u*v - v^2) = (u-v)^2 := by ring

/-- The midpoint of adjacent labels has a strict Jensen loss of one half,
    given that one of the two adjacent vertices is optimal there. -/
theorem midpoint (a : ℝ) :
    (a^2 + (a+1)^2)/2 - (2*(a+1/2)*a - a^2) = 1/2 := by ring

/-- An integral address cannot lie strictly between consecutive labels. -/
theorem tied (a j : ℤ) :
    2*(2*a+1)*j - 2*j^2 ≤ 2*(2*a+1)*a - 2*a^2 := by
  by_cases h : j ≤ a
  · nlinarith [mul_nonneg (sub_nonneg.mpr h) (show (0:ℤ) ≤ a + 1 - j by omega)]
  · nlinarith [mul_nonneg (show (0:ℤ) ≤ j-a by omega)
                (show (0:ℤ) ≤ j-(a+1) by omega)]

/-- Domination of all changed bits in an integer group. -/
theorem mismatch (a j : ℤ) (width flips : ℤ) (bound : flips ≤ width)
    (hw : 0 ≤ width) (atEq : a = j → flips = 0) :
    flips ≤ width * (a-j)^2 := by
  by_cases h : a = j
  · simp [atEq h, h]
  have one : 1 ≤ (a-j)^2 := by
    rcases lt_or_gt_of_ne h with ha | ha
    · nlinarith [show a+1 ≤ j by omega]
    · nlinarith [show j+1 ≤ a by omega]
  exact bound.trans (by simpa using mul_le_mul_of_nonneg_left one hw)

/-- One coordinate's payment, permitting either sign for the coefficient. -/
theorem payment (u v w : ℕ) (c k : ℝ) (hu : u ≤ 1) (hv : v ≤ 1)
    (lo : -k ≤ c) (hi : c ≤ k) (agree : u ≠ v → 1 ≤ w) :
    0 ≤ c * ((u : ℝ) - v) + k * w := by
  have hk : 0 ≤ k := by linarith
  by_cases h : u = v
  · rw [h, sub_self, mul_zero, zero_add]
    positivity
  have hw : (1:ℝ) ≤ w := by exact_mod_cast agree h
  have hkw : k ≤ k * w := by simpa using mul_le_mul_of_nonneg_left hw hk
  have cases : (u = 1 ∧ v = 0) ∨ (u = 0 ∧ v = 1) := by omega
  rcases cases with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ <;> simp <;> linarith

/-- For pair products, the sum of the two changes pays at least one
    whenever the pair product changes. -/
theorem pair_flips (a b c d : ℕ) (h : a*b ≠ c*d) :
    1 ≤ (if a = c then 0 else 1) + (if b = d then 0 else 1) := by
  by_cases ha : a = c <;> by_cases hb : b = d <;> simp_all

/-- Aggregate payment identity after grouping the singleton and pair costs. -/
theorem aggregate (d k g v l p change gap : ℝ)
    (poly : g = v + l + p) :
    v + (l + (2*k-d+1)*change) + (p + (d-1)*change) +
      2*k*(gap-change) = g + 2*k*gap := by
  rw [poly]
  ring

/-- Exactly one of the rows in the adverse average carries target loss. -/
theorem pin (bit : ℕ) (hb : bit ≤ 1) :
    (((1 + bit : ℕ) : ℤ)-1) * (((1 + bit : ℕ) : ℤ)-2) = 0 := by
  have : bit = 0 ∨ bit = 1 := by omega
  rcases this with rfl | rfl <;> decide

#print axioms price
#print axioms midpoint
#print axioms tied
#print axioms mismatch
#print axioms payment
#print axioms pair_flips
#print axioms aggregate
#print axioms pin
end GroupedPolygons
