import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SiblingLabel

theorem randomize (p c : ℝ) :
    2*((1+p-c)/2) - 1 = p-c := by ring

theorem threshold (p c h : ℝ) (e : h ≤ c) :
    p-c ≤ |p-h| := by linarith [le_abs_self (p-h)]

theorem compareSign (p h k : ℝ) (u : -1 ≤ k) (v : k ≤ 1)
    (q : k*h = |h|) : |p| - 2*|p-h| ≤ k*p := by
  have tri : |p| ≤ |p-h|+|h| := by
    simpa using abs_add_le (p-h) h
  rcases le_total p h with w | w
  · nlinarith [neg_le_abs (p-h), mul_nonneg (sub_nonneg.mpr v) (sub_nonneg.mpr w)]
  · nlinarith [le_abs_self (p-h), mul_nonneg (show 0 ≤ k+1 by linarith) (sub_nonneg.mpr w)]

theorem progress (δ d k : ℝ) (h : 0 < δ) (b : 3*δ/2 ≤ d)
    (q : d^2-8*(δ^2/1000) ≤ k*d) : 7*δ/5 < k := by
  by_contra! a
  nlinarith [mul_nonneg (sub_nonneg.mpr b) (show 0 ≤ d+δ/10 by linarith),
    mul_nonneg (show 0 ≤ 7*δ/5-k by linarith) (show 0 ≤ d by linarith),
    sq_pos_of_pos h]

#print axioms randomize
#print axioms threshold
#print axioms compareSign
#print axioms progress
end SiblingLabel
