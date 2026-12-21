import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace NearFull

noncomputable def gain (s : ℝ) := (3*s-s^3)/2

theorem bounded (s : ℝ) (lo : -1 ≤ s) (hi : s ≤ 1) :
    -1 ≤ gain s ∧ gain s ≤ 1 := by
  unfold gain
  constructor
  · nlinarith [mul_nonneg (sq_nonneg (1+s)) (show 0 ≤ 2-s by linarith)]
  · nlinarith [mul_nonneg (sq_nonneg (1-s)) (show 0 ≤ 2+s by linarith)]

theorem sineMoment (s : ℝ) :
    gain s * s / 2 = (9 - 8*(1-2*s^2) - (1-8*s^2+8*s^4))/32 := by
  unfold gain
  ring

theorem separation (a b c : ℝ) (ha : a ≤ 1/64) (hb : b ≤ 1/64)
    (hc : c ≤ 1/64) :
    1/8 < ((9 - 8*a - b)/32 - c)/2 := by linarith

theorem gridNorm (B d N : ℝ) (hB : 0 ≤ B) (hN : 0 < N)
    (small : 2*d^2 ≤ N) (h : B*N ≤ N + B*d^2) : B ≤ 2 := by
  nlinarith [mul_le_mul_of_nonneg_left small hB]

theorem treeBudget (cost start left step : ℝ) (p : 0 < step)
    (a : 0 ≤ left) (h : left + cost*step ≤ start) :
    cost ≤ start/step := by
  rw [le_div_iff₀ p]
  linarith

#print axioms bounded
#print axioms sineMoment
#print axioms separation
#print axioms gridNorm
#print axioms treeBudget

end NearFull
