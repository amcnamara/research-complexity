import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

namespace MinorityMixture
open Finset

variable {J : Type*}

/-- t is the indicator of a strict slot, s the indicator of a strict
positive slot. This also holds for signed weights, including the anchor. -/
theorem mix (I : Finset J) (w t s g : J → ℝ) (unit : ∑ j ∈ I, w j = 1)
    (v : ℝ) :
    (∑ j ∈ I, w j * ((1-t j) * max (g j) 0 + s j * g j)) =
      (1-∑ j ∈ I, w j*t j) * max v 0 + (∑ j ∈ I, w j*s j) * v +
      (∑ j ∈ I, w j * (max (g j) 0 - max v 0)) +
      ∑ j ∈ I, w j * ((t j * max v 0 - s j*v) -
        (t j * max (g j) 0 - s j*g j)) := by
  have h : (1-∑ j ∈ I, w j*t j) * max v 0 =
      ∑ j ∈ I, (w j - w j*t j) * max v 0 := by
    rw [← sum_mul, sum_sub_distrib, unit]
  rw [h, sum_mul, ← sum_add_distrib, ← sum_add_distrib, ← sum_add_distrib]
  exact sum_congr rfl fun j _ => by ring

/-- If just one alternative changes the gap or imposes a strict bit,
the predicted aggregate is already exact at this coordinate. -/
theorem oneChange (t s g b : ℝ) (others : Finset J) (d : J → ℝ)
    (silent : ∀ j ∈ others, d j = b) :
    max b 0 + (((1-t)*max g 0 + s*g) - max b 0) +
        ∑ j ∈ others, (max (d j) 0 - max b 0) =
      (1-t)*max (b + (g-b) + ∑ j ∈ others, (d j-b)) 0 +
        s*(b + (g-b) + ∑ j ∈ others, (d j-b)) := by
  have eq₁ : (∑ j ∈ others, (d j-b)) = 0 :=
    sum_eq_zero fun j h => sub_eq_zero.mpr (silent j h)
  have eq₂ : (∑ j ∈ others, (max (d j) 0 - max b 0)) = 0 :=
    sum_eq_zero fun j h => by rw [silent j h, sub_self]
  rw [eq₁, eq₂, add_zero, add_zero, add_sub_cancel]
  ring

/-- The lower bound on exactly one success uses only singleton and
pair probabilities. Here a ≤ multiplicity < 2a, p = 1/(4a). -/
theorem hit (p a m q : ℝ) (hp : 0 ≤ p) (eq : 4*a*p = 1)
    (lo : a ≤ m) (hi : m ≤ 2*a)
    (union : m*p*(1-m*p) ≤ q) : (1:ℝ)/8 ≤ q := by
  have l : (1:ℝ)/4 ≤ m*p := by linarith [mul_le_mul_of_nonneg_right lo hp]
  have h : m*p ≤ (1:ℝ)/2 := by linarith [mul_le_mul_of_nonneg_right hi hp]
  nlinarith [mul_nonneg (sub_nonneg.mpr l) (sub_nonneg.mpr h)]

/-- Telescoping error with the effective signed slope of the kept gate. -/
theorem outputError (x y g h t s z e : ℝ)
    (desired : x = (1-t)*max g 0 + s*g + e)
    (actual : y = (1-t)*max h 0 + s*h)
    (secant : max g 0 - max h 0 = z*(g-h)) :
    x-y = e + (s+(1-t)*z)*(g-h) := by
  rw [desired, actual]
  linear_combination (1-t) * secant

#print axioms mix
#print axioms oneChange
#print axioms hit
#print axioms outputError
end MinorityMixture
