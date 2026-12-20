import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace WindowFilter
open Finset
variable {ι : Type*} [Fintype ι]

-- Fix a hidden start and an observation. Include an arbitrary reset at zero mass.
theorem disintegrate (k reset : ι → ℝ) (hk : ∀ i, 0 ≤ k i)
    (z : ι) :
    (∑ i, k i) * (if ∑ i, k i = 0 then reset z else k z / (∑ i, k i)) = k z := by
  split
  next hz =>
    have h := single_le_sum (s := univ) (f := k) (fun i _ => hk i) (mem_univ z)
    rw [hz, zero_mul]
    exact le_antisymm (hk z) (h.trans_eq hz)
  next hz => exact mul_div_cancel₀ _ hz

-- Prefix masses p,r; true conditional A; local conditional B.
theorem step (p r : ℝ) (hp : 0 ≤ p) (A B : ι → ℝ) (hb : ∀ i, 0 ≤ B i)
    (h : ∑ i, B i = 1) :
    ∑ i, |p*A i - r*B i| ≤ p * (∑ i, |A i - B i|) + |p-r| := by
  calc
    _ ≤ ∑ i, (p * |A i - B i| + |p-r| * B i) := by
      apply sum_le_sum
      intro i _
      rw [show p*A i - r*B i = p*(A i-B i)+(p-r)*B i by ring]
      apply le_trans (abs_add_le _ _)
      rw [abs_mul, abs_mul, abs_of_nonneg hp, abs_of_nonneg (hb i)]
    _ = _ := by rw [sum_add_distrib, ← mul_sum, ← mul_sum, h, mul_one]

-- Squared conditional affinity with the equal-endpoint law is at most 1/2.
theorem affinity (a b c d : ℝ) (h : a^2 + b^2 = 1) (g : c^2 + d^2 = 1) :
    (a*c+b*d)^2 ≤ 1 := by
  calc
    _ ≤ (a^2+b^2)*(c^2+d^2) := by nlinarith only [sq_nonneg (a*d-b*c)]
    _ = _ := by rw [h,g,one_mul]

#print axioms disintegrate
#print axioms step
#print axioms affinity
end WindowFilter
