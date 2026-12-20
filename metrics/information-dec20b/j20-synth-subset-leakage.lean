import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SubsetLeakage

theorem population (s t v : ℝ) (hs : 1 < s) (ht : 0 < t) :
    ((t/s)*v + (t*(t-1)/(s*(s-1)))*(-v))/t^2 =
    (s-t)/(t*(s-1))*(v/s) := by
  have h : 0 < s := by linarith
  have h' : 0 < s-1 := by linarith
  field_simp
  ring

theorem packing (total removed m b : ℝ) (ht : 0 < total)
    (hr : removed ≤ total*b) (hm : 0 ≤ m)
    (hc : total/2 ≤ m*removed) :
    1/2 ≤ m*b := by
  apply le_of_mul_le_mul_left _ ht
  nlinarith only [hc, mul_le_mul_of_nonneg_left hr hm]

theorem retained (total bad loss c : ℝ) (hc : 0 < c)
    (hb : bad*(2*c) ≤ loss) (hl : loss ≤ total*c) :
    bad ≤ total/2 := by
  apply le_of_mul_le_mul_right _ hc
  linarith

theorem digits (t l d : ℝ) (ht : 1 ≤ t) (hl : 8 ≤ l)
    (hd : t/2*(l-2)-2 ≤ d) : t*l/8 ≤ d := by
  nlinarith

#print axioms population
#print axioms packing
#print axioms retained
#print axioms digits
end SubsetLeakage
