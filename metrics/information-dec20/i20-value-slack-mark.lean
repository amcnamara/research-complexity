import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace SlackMark

/-- Two positions under the decoupled law, two changes of one-site
    measure in each direction, and one bound per unobserved answer. -/
theorem marked (a q g ga u v h k : ℝ)
    (base : 0 ≤ q) (unit : q ≤ 1) (err : 0 ≤ h)
    (offtag : g-u ≤ 2*k)
    (toRef : u-v ≤ 2*h)
    (posterior : v ≤ q*q*ga) (back : ga-a ≤ 2*h) :
    g ≤ q*q*a + 4*h + 2*k := by
  have hh : q*q ≤ 1 := by nlinarith
  have hq := mul_le_mul_of_nonneg_left back (mul_self_nonneg q)
  nlinarith only [mul_nonneg (sub_nonneg.mpr hh) err, hq, offtag, toRef,
    posterior]

theorem separation (a g r : ℝ) (mass : 1/2 ≤ a)
    (accuracy : g ≤ (16/25)*a+r) : 9/50-r ≤ a-g := by
  linarith

#print axioms marked
#print axioms separation
end SlackMark
