import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace PersistentFilter

theorem masked (p s : ℝ) : (p-s)^2-p^2 ≤ 2*(p-s)*(-s) := by
  nlinarith [sq_nonneg s]

theorem debit (a b c : ℝ) (h : 0 ≤ a) (u : a ≤ b) (v : a ≤ c) :
    a^2 ≤ b*c := by
  nlinarith [mul_nonneg (sub_nonneg.mpr u) (sub_nonneg.mpr v)]

/-- Discounted cost bound by the discounted sum of squares of the fresh
debits. If B updates to B + b² the inequality persists. -/
theorem discount (B b a s : ℝ) (ha : 0 ≤ a) (hb : a ≤ 1)
    (h : s^2 ≤ a*B) : ((1-a)*s+a*b)^2 ≤ a*(B+b^2) := by
  have h1 : (1-a)*s^2 ≤ a*B := by nlinarith [mul_nonneg ha (sq_nonneg s)]
  have h2 := mul_nonneg (sub_nonneg.mpr hb) ha
  linarith [mul_nonneg h2 (sq_nonneg (s-b))]

#print axioms masked
#print axioms debit
#print axioms discount
end PersistentFilter
