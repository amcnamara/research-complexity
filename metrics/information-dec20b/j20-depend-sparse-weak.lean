import Mathlib.MeasureTheory.Measure.Haar.NormedSpace

namespace SparseWeak

theorem cancel (u a b c d e f g x y z : ℝ) :
    let L := fun i j k => u+a*i+b*j+c*k+d*i*j+e*i*k+f*j*k+g*i*j*k
    L x y z + L x (-y) (-z) + L (-x) y (-z) + L (-x) (-y) z =
    4*u+4*g*x*y*z := by
  dsimp
  ring

theorem robust (v C T K : ℝ) (h : 3/4*T ≤ C + 2*K) (hc : C ≤ 2*v) :
    3/8*T-K ≤ v := by
  linarith

theorem signal (r b g d k L : ℝ) (hr : 0 < r) (hb : 0 < b)
    (hb' : b ≤ 1/8) (hg : g ≤ b^2)
    (hk : k^2 = r*d)
    (hl : r*(3*b/8-g)-4*k-d ≤ L) (hL : L ≤ r*b/16) :
    r*b^2/1024 ≤ d := by
  by_contra! h
  have hs : k ≤ r*b/32 := by
    by_contra! bad
    have ht := mul_lt_mul_of_pos_left h hr
    have h0 : 0 < r*b/32 := by positivity
    nlinarith [mul_lt_mul_of_pos_left bad h0, sq_nonneg (k-r*b/32)]
  have hb2 : b^2 ≤ b/8 := by nlinarith
  nlinarith [mul_le_mul_of_nonneg_left hb2 hr.le,
    mul_le_mul_of_nonneg_left hg hr.le, mul_pos hr hb]

theorem activate (t : ℝ) (ht : 0 < t) :
    t * (1/t) = 1 ∧ t * (1-1/t) = t-1 := by
  constructor <;> field_simp

#print axioms cancel
#print axioms robust
#print axioms signal
#print axioms activate
end SparseWeak
