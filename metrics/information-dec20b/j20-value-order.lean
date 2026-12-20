import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ReadingOrder

/-- A simultaneous garbling sends any feasible binary response rows
to the two nearest endpoints. The multipliers are nonnegative. -/
theorem endpoints (u v p q : ℝ) (hu : 0 ≤ u) (hv : v ≤ 1)
    (hp : u ≤ p) (hq : q ≤ v) (h : p ≤ q) (hl : ℝ)
    (h0 : 0 ≤ hl) (h1 : hl ≤ 1) (he : hl*(v-u) = q-p) :
    0 ≤ p-hl*u ∧ p-hl*u+hl ≤ 1 ∧
    p-hl*u+hl*u = p ∧ p-hl*u+hl*v = q := by
  have hu' := mul_nonneg (sub_nonneg.mpr h1) hu
  have hv' := mul_nonneg (sub_nonneg.mpr h1) (sub_nonneg.mpr hv)
  have hp' := add_nonneg (sub_nonneg.mpr hp) h0
  have hq' := sub_nonneg.mpr h
  constructor
  · nlinarith
  constructor
  · nlinarith
  constructor <;> nlinarith

/-- A fair second letter can be used for every path at these tolerances,
because the signed differences have the same sign inside each first row. -/
theorem dominate (p q e : ℝ) (hp : 0 ≤ p) (hq : 3/8 ≤ q)
    (he : (1:ℝ)/4 * p ≤ e) :
    (p-e)/2 ≤ p*q ∧ p*(1-q) ≤ (p+e)/2 := by
  have := mul_nonneg hp (sub_nonneg.mpr hq)
  constructor <;> nlinarith

theorem parity :
    (5:ℝ)/8*(7/8) + 3/8*(5/8) = 1/2 + 9/32 := by norm_num

theorem strict (r s : ℝ)
    (hr : 2*(1/200)^2 - 16*(1/1024)^2 ≤ r)
    (hr' : r ≤ 2*(1/200)^2 / (3/8*(5/8)))
    (hs : (9/32-49/200)^2 - 16*(1/1024)^2 ≤ s) :
    0 < r ∧ r < 1/4000 ∧ 1/800 < s := by
  constructor
  · linarith
  constructor <;> linarith

#print axioms endpoints
#print axioms dominate
#print axioms parity
#print axioms strict
end ReadingOrder
