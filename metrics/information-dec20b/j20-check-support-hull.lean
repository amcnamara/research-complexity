import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace HullCheck
open Finset

/-- The summed zero-frequency directional estimate only needs a first
moment of the final normalized innovation. -/
theorem shift {I : Type*} (s : Finset I) (p z f : I → ℝ) (D B r e : ℝ)
    (hp : ∀ i, 0 ≤ p i) (hr : 0 ≤ r) (hf : ∀ i, |f i| ≤ r)
    (hz : ∑ i ∈ s, p i * |z i| ≤ B)
    (h : |D - ∑ i ∈ s, p i * z i * f i| ≤ e) : |D| ≤ e + B*r := by
  have aux : |∑ i ∈ s, p i * z i * f i| ≤ B*r := by
    refine (abs_sum_le_sum_abs _ _).trans ?_
    apply le_trans _ (mul_le_mul_of_nonneg_right hz hr)
    rw [sum_mul]
    apply sum_le_sum
    intro i _
    rw [abs_mul, abs_mul, abs_of_nonneg (hp i)]
    exact mul_le_mul_of_nonneg_left (hf i) (mul_nonneg (hp i) (abs_nonneg _))
  let v := ∑ i ∈ s, p i * z i * f i
  have t := abs_add_le (D - v) v
  rw [sub_add_cancel] at t
  exact t.trans (add_le_add h aux)

/-- Paying for independent smoothing by averaging translation losses.
The bound on each shift can depend on every lattice coordinate. -/
theorem smoothing {I : Type*} (s : Finset I) (p a b c : I → ℝ) (D L e : ℝ)
    (hp : ∀ i, 0 ≤ p i) (hs : ∑ i ∈ s, p i = 1)
    (ha : ∀ i, |D - (a i - b i)| ≤ L*c i)
    (he : |∑ i ∈ s, p i * (a i - b i)| ≤ e) :
    |D| ≤ e + L * (∑ i ∈ s, p i * c i) := by
  let v := ∑ i ∈ s, p i * (a i - b i)
  have key : D - v = ∑ i ∈ s, p i * (D - (a i - b i)) := by
    simp only [mul_sub, sum_sub_distrib, ← sum_mul, hs, one_mul, v]
  have h : |D - v| ≤ L * (∑ i ∈ s, p i * c i) := by
    rw [key, mul_sum]
    refine (abs_sum_le_sum_abs _ _).trans ?_
    apply sum_le_sum
    intro i _
    rw [abs_mul, abs_of_nonneg (hp i), mul_left_comm L]
    exact mul_le_mul_of_nonneg_left (ha i) (hp i)
  have t := abs_add_le v (D - v)
  rw [add_comm v, sub_add_cancel] at t
  exact t.trans (add_le_add he h)

#print axioms shift
#print axioms smoothing
end HullCheck
