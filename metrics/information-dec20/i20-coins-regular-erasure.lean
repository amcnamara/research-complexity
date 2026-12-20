import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ErasureArea

/-- Conditional inclusion under the tilt. The chord premise represents
1-exp(-s*d) ≥ d*(1-exp(-s)) on the unit interval. -/
theorem increment {p q t e m d : ℝ} (pos : 0 < q)
    (prob : p ≤ 1) (incl : 0 ≤ t)
    (odds : t - p = t * (1-p) * e)
    (edge : q - p = q * (1-p) * m)
    (chord : d*m ≤ e) :
    t * d * (1 - p/q) ≤ t - p := by
  have h := mul_le_mul_of_nonneg_left chord
    (mul_nonneg incl (sub_nonneg.mpr prob))
  have k : 1 - p/q = (1-p)*m := by
    apply mul_left_cancel₀ pos.ne'
    rw [mul_sub, mul_div_cancel₀ _ pos.ne']
    linarith
  rw [k, odds]
  linarith

theorem differential {g f b drift u : ℝ}
    (le : u ≤ 1) (hn : 0 ≤ u)
    (charge : (1-u)*b ≤ drift)
    (rank : f ≤ b) (dom : f ≤ g) :
    f - drift ≤ u*g := by
  nlinarith [mul_nonneg (sub_nonneg.mpr le) (sub_nonneg.mpr rank),
    mul_nonneg hn (sub_nonneg.mpr dom)]

theorem split {h0 h1 slope q b r a : ℝ}
    (mean : b = a*q + (1-a)*r) :
    h1 + (b-r)*slope - a*(h1 + (q-r)*slope - h0) =
    a*h0 + (1-a)*h1 := by
  rw [mean]
  ring

#print axioms increment
#print axioms differential
#print axioms split
end ErasureArea
