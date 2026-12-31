import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Algebra of the calibrated comparisons and the strict witness. -/
namespace RegisterBox

theorem difference (a b u h c g y : ℝ) :
    (h * (a-u)^2 + (c-g*y)*(a-u)) - (h * (b-u)^2 + (c-g*y)*(b-u)) =
    (a-b)*(h*(a+b-2*u)+c-g*y) := by ring

theorem refund (noise s h c g d b u y a : ℝ) :
    (noise+s*(h*b-2*h*u+c)-d*h-g) + h*(d+s*a) + g*(1-s*y)
      = noise+s*(h*(a+b-2*u)+c-g*y) := by ring

theorem base_nonnegative (noise s h c g d b u : ℝ)
    (hd : 2 ≤ d) (hs : -1 ≤ s ∧ s ≤ 1)
    (hh : 0 ≤ h ∧ h ≤ 2) (hc : 0 ≤ c ∧ c ≤ 1)
    (hg : g ≤ 2) (hb : 0 ≤ b ∧ b ≤ d) (hu : 0 ≤ u ∧ u ≤ 2*d)
    (hn : 16*(d+1) ≤ noise) :
    0 ≤ noise + s*(h*b-2*h*u+c) - d*h - g := by
  have l : -(8*d+1) ≤ h*b-2*h*u+c := by
    nlinarith [mul_nonneg hh.1 hb.1, mul_le_mul_of_nonneg_right hh.2 hu.1]
  have r : h*b-2*h*u+c ≤ 8*d+1 := by
    nlinarith [mul_nonneg hh.1 hu.1, mul_le_mul_of_nonneg_right hh.2 hb.1]
  have low : -(8*d+1) ≤ s*(h*b-2*h*u+c) := by
    rcases le_total 0 s with hs' | hs'
    · nlinarith [mul_le_mul_of_nonneg_left l hs']
    · nlinarith [mul_le_mul_of_nonpos_left r hs']
  nlinarith [mul_le_mul_of_nonneg_left hh.2 (show 0 ≤ d by linarith)]

theorem two_reserves (w v r : ℝ) (hr : 0 ≤ r) (hw : 2*r ≤ w) (hv : 2*r ≤ v) :
    0 ≤ w-r ∧ 0 ≤ v-2*r ∧ (w-r)*1+r = w*1 ∧
      (v-2*r)*(1/2)+r = v*(1/2) := by
  refine ⟨by linarith, by linarith, ?_, ?_⟩ <;> ring

/-- Any optimal dual on a price with a strict primal witness excludes
this physical row, even for a rescaled output. -/
theorem inactive (mult slack scale : ℝ) (hp : 0 < slack) (hs : 0 < scale)
    (zero : mult * (scale * slack) = 0) : mult = 0 :=
  (mul_eq_zero.mp zero).resolve_right (mul_pos hs hp).ne'

#print axioms difference
#print axioms refund
#print axioms base_nonnegative
#print axioms two_reserves
#print axioms inactive
end RegisterBox
