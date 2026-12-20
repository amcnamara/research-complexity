import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace LevelAccess

/-- Bound loss of one parity product when a cell is changed.
p is its target weight, x its fit, v and u remaining product weights. -/
theorem loss (p x v u : ℝ) (hp : 0 ≤ p) (hh : p ≤ 1)
    (hx : 0 ≤ x) (hu : 0 ≤ u) (hv' : v ≤ 1) :
    p*v-x*u ≤ max (p-x) 0 + max (v-u) 0 := by
  have a := min_le_left p x
  have b := min_le_right p x
  have c := le_min hp hx
  have d := mul_le_mul_of_nonneg_left (le_max_left (v-u) 0) c
  have e := mul_le_of_le_one_left (le_max_right (v-u) 0) (a.trans hh)
  have f := mul_le_of_le_one_right (sub_nonneg.mpr a) hv'
  have g := mul_le_mul_of_nonneg_right b hu
  have h : p-min p x ≤ max (p-x) 0 := by
    rcases le_total p x with h|h
    · rw [min_eq_left h, sub_self]; exact le_max_right _ _
    · rw [min_eq_right h]; exact le_max_left _ _
  linarith

theorem odds (a b c d t : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hc : 0 ≤ c) (hd : 0 ≤ d) (h : a+b+c+d ≤ t) :
    a*b*c*d ≤ (t/4)^4 := by
  have x : 0 ≤ a*b := mul_nonneg ha hb
  have y : 0 ≤ c*d := mul_nonneg hc hd
  have xy : 0 ≤ (a+b)*(c+d) := mul_nonneg (add_nonneg ha hb) (add_nonneg hc hd)
  have z : (a+b)*(c+d) ≤ t^2/4 := by nlinarith [sq_nonneg (a+b-(c+d))]
  have ma : a*b ≤ (a+b)^2/4 := by nlinarith [sq_nonneg (a-b)]
  have mb : c*d ≤ (c+d)^2/4 := by nlinarith [sq_nonneg (c-d)]
  have mn := mul_le_mul ma mb y (x.trans ma)
  have sq := mul_le_mul z z xy (xy.trans z)
  linarith

theorem fixedCost (a b : ℝ)
    (h : 1-a ≤ (1/4:ℝ)^4)
    (k : 2081/10000-b ≤ ((2081/10000:ℝ)/4)^4) :
    6/5 < a+b := by linarith

theorem restrictCost (p q x y : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) :
    min (p*x) (q*y) ≤ max p q * min x y := by
  rcases le_total x y with h|h
  · rw [min_eq_left h]
    exact (min_le_left _ _).trans (mul_le_mul_of_nonneg_right (le_max_left _ _) hx)
  · rw [min_eq_right h]
    exact (min_le_right _ _).trans (mul_le_mul_of_nonneg_right (le_max_right _ _) hy)

#print axioms loss
#print axioms odds
#print axioms fixedCost
#print axioms restrictCost
end LevelAccess
