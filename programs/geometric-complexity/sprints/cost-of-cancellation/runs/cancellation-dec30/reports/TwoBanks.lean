import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace TwoBanks
open Finset

/-- In either orientation the remaining product variation is bilinear
minus one linear reading on the unfixed bank. -/
theorem leftShift (x y q : ℝ) : x*y - q*y = (x-q)*y := by ring
theorem rightShift (x y q : ℝ) : x*y - x*q = x*(y-q) := by ring

/-- Count common remaining slots on a whole Cartesian product.
The one-sided cut u is checked only on the slots in s. -/
theorem intersection {X Y I : Type*} (a : Finset X) (b : Finset Y)
    (s : Finset I) (f : X → I → ℝ) (g : Y → I → ℝ)
    (u t : ℝ) (hu : 0 ≤ u) (hg : ∀ y i, 0 ≤ g y i)
    (small : ∀ i ∈ s, ∑ x ∈ a, f x i ≤ u)
    (budget : ∀ y ∈ b, ∑ i ∈ s, g y i ≤ t) :
    ∑ y ∈ b, ∑ x ∈ a, ∑ i ∈ s, f x i * g y i ≤
      ∑ _y ∈ b, u*t := by
  refine sum_le_sum fun y hy => ?_
  rw [sum_comm]
  calc
    _ ≤ ∑ i ∈ s, u * g y i := by
      refine sum_le_sum fun i hi => ?_
      rw [← sum_mul]
      exact mul_le_mul_of_nonneg_right (small i hi) (hg y i)
    _ = u * ∑ i ∈ s, g y i := by rw [mul_sum]
    _ ≤ u*t := mul_le_mul_of_nonneg_left (budget y hy) hu

/-- The dimension budget leaves at least half the blocks small. -/
theorem half (k m large total : ℕ) (hm : 0 < m)
    (spent : large * m^2 ≤ 4*total) (available : 8*total ≤ k*m^2) :
    2*large ≤ k := by
  have hs : 0 < m^2 := Nat.pow_pos hm
  apply Nat.le_of_mul_le_mul_right _ hs
  rw [mul_assoc]
  omega

/-- Scalar comparison in the thin-intersection bound, before rounding. -/
theorem thin (k m r t s : ℝ) (hk : 0 < k) (hm : 0 < m)
    (hr : 0 < r) (hs : k*m^2 < 16*(s+1))
    (ht : 1024^2 * t^2 * r ≤ k^2 * m^3) :
    128 * t^2 * r ≤ k*m*(s+1) := by
  have h := mul_lt_mul_of_pos_left hs (mul_pos hk hm)
  have nn : 0 ≤ t^2 * r := mul_nonneg (sq_nonneg _) (le_of_lt hr)
  linarith only [ht, h, nn]

/-- Paying for a rare event using entropy loss. -/
theorem rare (info prob logCost : ℝ) (h : prob*logCost - 1 ≤ info) :
    prob*logCost ≤ info + 1 := by linarith

end TwoBanks
