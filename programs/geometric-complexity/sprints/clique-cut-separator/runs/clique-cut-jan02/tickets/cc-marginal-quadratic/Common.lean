import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CommonLabels

/-- A common label is universal. For a fractional common fraction, every
    incident weight is equal. -/
theorem flat (M h p q t c : ℝ) (hc : c < t) (hp : t-c = p*(M-h))
    (hq : t-c = q*(M-h)) : p = q := by
  have hmul : (p-q)*(M-h) = 0 := by linarith
  rcases mul_eq_zero.mp hmul with eq|eq
  · exact sub_eq_zero.mp eq
  · rw [eq, mul_zero] at hp
    linarith

/-- Two counts of incidence force the flat weight to be half the mass. -/
theorem half (M r s p : ℝ) (hs : r < s) (hp : 0 < p)
    (h : p*(r*M-s*p) = (2*r-s)*p*(M-p)) : M = 2*p := by
  have hz : p*(s-r)*(M-2*p) = 0 := by linarith
  exact sub_eq_zero.mp ((mul_eq_zero.mp hz).resolve_left
    (mul_pos hp (sub_pos.mpr hs)).ne')

/-- The size lower bound makes a fractional universal label too large
    to coexist with a second one. -/
theorem large (t c s r : ℝ) (ht : 0 < t) (hr : 1 < r)
    (hs : 3*r < 2*s) (h : (r-1)*c = (s-r)*t) : t < 2*c := by
  by_contra! hn
  have hl := mul_le_mul_of_nonneg_left hn (sub_pos.mpr hr).le
  linarith [mul_pos (sub_pos.mpr hs) ht]

/-- The local union bound forces adjacent exclusive vertices to be
    in the same positive component. -/
theorem close (a b c h : ℝ) (hh : 0 < h) (ha : a = h) (hb : b = h)
    (ht : a+b-h ≤ c) : 0 < c := by linarith

#print axioms flat
#print axioms half
#print axioms large
#print axioms close
end CommonLabels
