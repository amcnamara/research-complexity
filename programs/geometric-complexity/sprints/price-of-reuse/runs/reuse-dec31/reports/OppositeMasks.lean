import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/-! Algebra used in the two selector projections. -/
open Finset
namespace OppositeMasks

theorem mixed (a b shift : ℝ) :
    (shift + a*b) - (shift + a*0) - (shift + 0*b) + (shift + 0*0) =
    a*b := by ring

theorem toggle (a b : ℝ) :
    (1-a)*(1-b) - (0-a)*(0-b) = 1-a-b := by ring

/-- Orient the first toggle so that the left value is positive and
the right value negative. Either sign of the half toggle works on the left. -/
theorem opposite (x y u v : ℝ) (hx : 0 < x) (hu : u < 0)
    (hy : -x ≤ y) (hy' : y ≤ x) :
    (0 < x + y/2 ∧ u + v/2 < 0) ∨ (0 < x - y/2 ∧ u - v/2 < 0) := by
  rcases le_total v 0 with h|h
  · left; constructor <;> linarith
  · right; constructor <;> linarith

/-- If two chosen preimages have identical slack on a collection of
positions, those positions cannot generate a differential separating them. -/
theorem noCommon {ι : Type} (s : Finset ι) (d c : ι → ℝ) (x : ℝ)
    (different : x ≠ 0) (tight : ∀ i ∈ s, d i = 0) :
    x ≠ ∑ i ∈ s, c i * d i := by
  have e : ∑ i ∈ s, c i * d i = 0 := sum_eq_zero fun i hi => by
    rw [tight i hi, mul_zero]
  rwa [e]

/-- Sum of the two support budgets bounds the product term after sampling. -/
theorem twoSided (a b delta c : ℝ) (h : 0 ≤ delta)
    (le : c ≤ a * (delta * b)) :
    c ≤ delta*((a+b)/2)^2 := by
  nlinarith [mul_nonneg h (sq_nonneg (a-b))]

/-- Keep the cost of the charged path only once. -/
theorem pathCharge {ι : Type} (s : Finset ι) (c q : ι → ℝ) (base price b : ℝ)
    (each : ∀ i ∈ s, base * q i ≤ c i + price)
    (budget : ∑ i ∈ s, c i ≤ b) :
    base * (∑ i ∈ s, q i) ≤ b + s.card * price := by
  rw [mul_sum]
  have le := sum_le_sum each
  rw [sum_add_distrib, sum_const, nsmul_eq_mul] at le
  exact le.trans (add_le_add_right budget _)

#print axioms mixed
#print axioms toggle
#print axioms opposite
#print axioms noCommon
#print axioms twoSided
#print axioms pathCharge
end OppositeMasks
