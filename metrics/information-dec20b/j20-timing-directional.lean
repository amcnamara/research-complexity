import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace DirectionalAdvice

/-- The row is indexed by a clean symbol. The outgoing noise probability
is a. The inverse strengths for this symbol and its opposite are u and v. -/
theorem ordered (a u v x y : ℝ) :
    (1-a)*((1+u)*x-u*y) + a*((1+v)*y-v*x) =
      x + (a-(1-a)*u+a*v)*(y-x) := by ring

/-- d U = a, d V = b and d = 1-a-b. -/
theorem centered (a b d U V u v : ℝ) (hd : d = 1-a-b)
    (hu : d*U = a) (hv : d*V = b) (hp : 0 < d) :
    a-(1-a)*u+a*v = -(1-a)*(u-U)+a*(v-V) := by
  apply mul_left_cancel₀ (ne_of_gt hp)
  calc
    _ = d*(-(1-a)*u+a*v) + d*a := by ring
    _ = d*(-(1-a)*u+a*v) + (1-a)*(d*U) - a*(d*V) := by
      rw [hu, hv, hd]; ring
    _ = _ := by ring

/-- Convexity controls either signed combination without needing
independence of the two errors within the same site. -/
theorem variance (a e f : ℝ) (h0 : 0 ≤ a) (h1 : a ≤ 1) :
    (-(1-a)*e + a*f)^2 ≤ (1-a)*e^2 + a*f^2 := by
  have h := mul_nonneg (mul_nonneg h0 (sub_nonneg.mpr h1)) (sq_nonneg (e+f))
  nlinarith only [h]

/-- Variance upper bounds s² and s*t/d imply the
direction-uniform estimate even for nearly singular channels. -/
theorem gridCap (d t s w : ℝ) (hd : d = 1-t)
    (hs : 0 ≤ s) (h1 : s ≤ 1) (hw : 0 ≤ w)
    (hsmall : w ≤ s^2) (hlarge : d*w ≤ s*t) :
    w ≤ 2*s*t := by
  by_cases h : 1/2 ≤ d
  · nlinarith only [hlarge, mul_nonneg (sub_nonneg.mpr h) hw]
  · have ht : s ≤ 2*t := by linarith
    nlinarith only [hsmall, mul_le_mul_of_nonneg_left ht hs]

/-- Combined constant and sign coefficient sum norms. -/
theorem price (u v : ℝ) (hu : 0 ≤ u) (hv : 0 ≤ v) :
    (1+u+v)+(|u-v|+u+v)/2 ≤ (1+u+v)^2 := by
  have h : |u-v| ≤ u+v := abs_le.mpr ⟨by linarith, by linarith⟩
  nlinarith only [h, sq_nonneg (u+v)]

#print axioms ordered
#print axioms centered
#print axioms variance
#print axioms gridCap
#print axioms price
end DirectionalAdvice
