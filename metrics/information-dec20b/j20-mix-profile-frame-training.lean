import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

namespace FrameTraining

theorem eliminate (a b c : ℝ) (ha : a ≠ 0) :
    a * (-b/a)^2 + 2 * (-b/a)*b + c = c - b^2/a := by
  field_simp
  ring

theorem zeroPivot (b c : ℝ) (hb : b ≠ 0) :
    2*((-1-c)/(2*b))*b + c = -1 := by
  field_simp
  ring

theorem unit (s : ℝ) (hs : 0 ≤ s) :
    4*s/(1+s)^2 + ((1-s)/(1+s))^2 = 1 := by
  have h : 1+s ≠ 0 := by linarith
  field_simp
  ring

/-- The two inverse stereographic images have squared distance
4(s+t-2a)/((1+s)(1+t)), with s,t squared norms and a inner product. -/
theorem sphere (s t a : ℝ) (hs : 0 ≤ s) (ht : 0 ≤ t) :
    2 - 2 * ((4*a+(1-s)*(1-t))/((1+s)*(1+t))) =
    4*(s+t-2*a)/((1+s)*(1+t)) := by
  have h : 1+s ≠ 0 := by linarith
  have h' : 1+t ≠ 0 := by linarith
  field_simp
  ring

theorem recovery (h p q a : ℝ) (h1 : 0 ≤ h) (h2 : h ≤ 1)
    (pop : 1-h^2/2-1/1000000 ≤ p)
    (lower : (1-1/1000000)*p ≤ q)
    (near : q ≤ a+1/1000000)
    (upper : a ≤ 1/2+2/1000000) :
    2-2*h ≤ (1/200)^2 := by
  have h3 : h^2 ≤ h := by nlinarith
  linarith

theorem budget (e : ℝ) (h : e ≤ 1/200 + 1/2048) :
    2*e + 1/40 + 1/80 ≤ 1/20 := by linarith

#print axioms eliminate
#print axioms zeroPivot
#print axioms unit
#print axioms sphere
#print axioms recovery
#print axioms budget
end FrameTraining
