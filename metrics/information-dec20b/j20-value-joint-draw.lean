import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace JointDraw

theorem step (x y r t : ℝ) (mono : x ≤ y) (bound : t ≤ r) :
    x+t*(y-x) ≤ (1-r)*x+r*y := by
  nlinarith [mul_nonneg (sub_nonneg.mpr bound) (sub_nonneg.mpr mono)]

theorem levelMean :
    (5*(501/1000)+8*(4499/4000)+3*(1499/1000) : ℝ) = 16 := by
  ring

theorem bernoulliSplit (x p M t : ℝ) (h : x = t*p + t*M*(1-p)) :
    x = t*(p+(1-p)*M) := by rw [h]; ring

theorem upperGap (v e : ℝ) (hv : v ≤ 1249/10000) (he : e ≤ 1/200000) :
    v+17*e < 1/8 := by linarith

theorem lowerGap (v e : ℝ) (hv : 126/1000 ≤ v) (he : e ≤ 1/2000) :
    1/8 < v-e := by linarith

#print axioms step
#print axioms levelMean
#print axioms bernoulliSplit
#print axioms upperGap
#print axioms lowerGap

end JointDraw
