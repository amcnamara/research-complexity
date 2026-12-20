import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CountBit

/-- The positive tilt, on the central band, forces negative drift.
u is expansion minus one. v is the desired drift scale before the floor.
The comparison includes the weighted mass p lost by clipping. -/
theorem central (f g p u a b v : ℝ)
    (hf : 0 ≤ f) (hu : 0 ≤ u) (hu' : u ≤ 1)
    (hp : 0 ≤ p) (ht : 8*p ≤ u*f)
    (hg : (1+u)*g ≤ f+(1+u)*p)
    (ha : 0 ≤ a) (hb : b ≤ a*u/8) (hv : v ≤ a*u/8) :
    b*f + a*(g-f) ≤ -v*f := by
  have h : g-f ≤ -u*f/4 := by
    by_contra! hz
    have hpos := mul_lt_mul_of_pos_left hz (show 0 < 1+u by linarith)
    have hup := mul_le_mul_of_nonneg_left hu' hp
    have huf := mul_le_mul_of_nonneg_left hu' (mul_nonneg hu hf)
    nlinarith
  nlinarith [mul_le_mul_of_nonneg_left h ha, mul_le_mul_of_nonneg_right hb hf,
             mul_le_mul_of_nonneg_right hv hf]

/-- An average near zero forces probability at least z/6
outside a region where the drift is at most minus z. -/
theorem tail (u z : ℝ) (hz : 0 < z) (hz' : z ≤ 1)
    (h : -z/2 ≤ 2*u-z*(1-u)) : z/6 ≤ u := by
  nlinarith

theorem gap (w s z c : ℝ)
    (hw : 0 < w) (hs : 0 < s) (hz : 0 < z)
    (h : 2*w*s*(z/6)^2 ≤ 2*c) : 0 < c := by
  have hh : 0 < 2*w*s*(z/6)^2 := by positivity
  linarith

#print axioms central
#print axioms tail
#print axioms gap
end CountBit
