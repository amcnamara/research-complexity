import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PriceShadow

/-- The two choices of the new parabolic coordinate both telescope. -/
theorem step (x y c : ℝ) (h : y = x ∨ y = c - x) :
    x^2 + c*(y-x) = y^2 := by
  rcases h with h|h <;> rw [h] <;> ring

/-- On the chosen level there is a strict gap to every other index. -/
theorem expose (u s i j : ℝ) (hu : 0 < u) (hs : s = i*u) (hne : i ≠ j) :
    2*j*s - j^2*u < 2*i*s - i^2*u := by
  rw [hs]
  have h := mul_pos (sq_pos_of_ne_zero (sub_ne_zero.mpr hne)) hu
  linarith only [h]

/-- An irrelevant high hit count leaves index zero optimal. -/
theorem endpoint (u s i : ℝ) (hu : 0 ≤ u) (hs : s ≤ 0) (hi : 0 ≤ i) :
    2*i*s - i^2*u ≤ 0 := by
  have h := mul_nonpos_of_nonneg_of_nonpos hi hs
  linarith [mul_nonneg (sq_nonneg i) hu]

/-- Three forced hits suffice on every hard row. -/
theorem triple (h : ℝ) (hh : 3 ≤ h) : 1 ≤ (h-1)*(h-2)/2 := by
  nlinarith [mul_nonneg (by linarith : 0 ≤ h) (by linarith : 0 ≤ h-3)]

/-- A scalar can be transported through each of two membership
indices. Only the two endpoint implications are needed. -/
theorem select (c y b t : ℝ) (hb : b = 0 ∨ b = 1)
    (zero : |y| ≤ t*b) (one : |y-c| ≤ t*(1-b)) : y = b*c := by
  rcases hb with hb|hb
  · rw [hb, mul_zero] at zero
    rw [hb, zero_mul]
    exact abs_nonpos_iff.mp zero
  · rw [hb, sub_self, mul_zero] at one
    rw [hb, one_mul]
    exact sub_eq_zero.mp (abs_nonpos_iff.mp one)

/-- Sorting strict marginal scores forces the increasing permutation. -/
theorem exchange (a b x y : ℝ) (hab : a < b) (hxy : x < y) :
    a*y+b*x < a*x+b*y := by
  linarith [mul_pos (sub_pos.mpr hab) (sub_pos.mpr hxy)]

/-- Collect the two coefficients to be routed. Here t is the
total scaled box weight, and h is the sum of charged pair masses. -/
theorem collect (u v x y n t h : ℝ) :
    2*x*(n*(4*(u-v)-u))-y*u + t*(u-v)-h =
      (6*x*n-y+t)*u + (-8*x*n-t)*v-h := by ring

/-- Pull back every old contact, retaining the full additive
correction on the columns for losing vertices. -/
theorem payment (m a b : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    (a+b = 0 → a = 0 ∧ b = 0) ∧ m+(a+b) = (m+a)+b := by
  constructor
  · intro h
    constructor <;> linarith
  · ring

#print axioms step
#print axioms expose
#print axioms endpoint
#print axioms triple
#print axioms select
#print axioms exchange
#print axioms collect
#print axioms payment

end PriceShadow
