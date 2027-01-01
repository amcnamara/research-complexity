import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp

namespace AntipodePayment
open Finset

/-- The column share at a preferred sign, including the zero denominator. -/
theorem share (a b : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    (a+b)*(1/2 + (a-b)/(2*(a+b))) = a := by
  by_cases h : a+b = 0
  · rw [h, zero_mul]
    linarith
  · field_simp
    ring

theorem bounded (a b : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    |(a-b)/(2*(a+b))| ≤ 1/2 := by
  by_cases h : a+b = 0
  · rw [h]
    norm_num
  have hd : 0 < 2*(a+b) := mul_pos (by norm_num) (lt_of_le_of_ne (add_nonneg ha hb) (Ne.symm h))
  rw [abs_le]
  constructor
  · rw [le_div_iff₀ hd]
    linarith
  · rw [div_le_iff₀ hd]
    linarith

theorem flip (a b r : ℝ) :
    (a - (a+b)*(1/2+r)) + (b - (a+b)*(1/2-r)) = 0 := by ring

/-- One local Hamming charge covers a signed difference of characters. -/
theorem charge (c x y k m : ℝ) (hc : |c| ≤ k/2) (hm : 0 ≤ m)
    (bound : |x-y| ≤ 2) (diff : x ≠ y → 1 ≤ m) :
    0 ≤ k*m + c*(x-y) := by
  have hk : 0 ≤ k := by linarith [abs_nonneg c]
  by_cases h : x = y
  · rw [h, sub_self, mul_zero, add_zero]
    positivity
  have b := mul_le_mul hc bound (abs_nonneg _) (by positivity)
  rw [← abs_mul] at b
  linarith [(abs_le.mp b).1, mul_le_mul_of_nonneg_left (diff h) hk]

theorem charge_total (k d m c x y : ℝ) :
    (k*m + c*(x-y)) + (k*(d-m) + c*(-x-y)) = k*d - 2*c*y := by ring

/-- One step of the product split for the antipodal indicator weights. -/
theorem split_mass (w a b : ℝ) (hw : 0 < w) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (la : a ≤ w) (lb : b ≤ w) :
    0 ≤ a*b/w ∧ 0 ≤ (w-a)*b/w ∧ 0 ≤ a*(w-b)/w ∧ 0 ≤ (w-a)*(w-b)/w ∧
    a*b/w + (w-a)*b/w = b ∧ a*b/w + a*(w-b)/w = a := by
  have ca := sub_nonneg.mpr la
  have cb := sub_nonneg.mpr lb
  refine ⟨by positivity, by positivity, by positivity, by positivity, ?_, ?_⟩ <;>
    field_simp <;> ring

/-- The constant part of one negative column splits into a common
    subtraction and the true midpoint deficit. -/
theorem offset_split (a delta loss : ℝ) (ha : a = delta+loss)
    (hd : 0 ≤ delta) (hl : 0 ≤ loss) :
    0 ≤ delta/a ∧ delta/a ≤ 1 ∧ (delta/a)*(2*a) = 2*delta ∧
    (1-delta/a)*a = loss := by
  by_cases h : a = 0
  · have hz : delta = 0 := by linarith
    have ht : loss = 0 := by linarith
    rw [h, hz, ht]
    norm_num
  have hp : 0 < a := lt_of_le_of_ne (by linarith) (Ne.symm h)
  refine ⟨by positivity, (div_le_iff₀ hp).mpr (by linarith), ?_, ?_⟩
  · field_simp
    ring
  · rw [sub_mul, div_mul_cancel₀ _ h]
    linarith

/-- One supported entry at every point of the half segment. -/
theorem half_segment (a b mass delta : ℝ) (opp : a+b=1)
    (hh : mass ≤ 1/2) (ha : 0 ≤ a) (hd : 0 < delta) :
    (1-mass)*a + mass*b - (2*mass*delta)/(2*delta) = (1-2*mass)*a ∧
    0 ≤ (1-2*mass)*a := by
  have e : 2*mass*delta/(2*delta) = mass := by field_simp; ring
  rw [e, show b = 1-a by linarith]
  constructor
  · ring
  · exact mul_nonneg (by linarith) ha

#print axioms share
#print axioms bounded
#print axioms flip
#print axioms charge
#print axioms charge_total
#print axioms split_mass
#print axioms offset_split
#print axioms half_segment
end AntipodePayment
