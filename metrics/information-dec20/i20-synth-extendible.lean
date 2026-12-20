import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ResponseMixture

theorem signTest (x : ℝ) : (if 0 ≤ x then (1 : ℝ) else -1)*x = |x| := by
  split
  · next hx => rw [one_mul, abs_of_nonneg hx]
  · next hx => rw [neg_one_mul, abs_of_neg (lt_of_not_ge hx)]

theorem productEntry (a b c d : ℝ) (ha : 0 ≤ a) (hd : 0 ≤ d) :
    |a*b - c*d| ≤ a*|b-d| + |a-c| * d := by
  calc
    _ = |a*(b-d)+(a-c)*d| := by congr 1; ring
    _ ≤ |a*(b-d)|+|(a-c)*d| := abs_add_le _ _
    _ = _ := by rw [abs_mul, abs_mul, abs_of_nonneg ha, abs_of_nonneg hd]

theorem oneRow (p q m e t : ℝ) (hm : 0 < m) (hp : m ≤ p) (hq : m ≤ q)
    (ht : 0 ≤ t) (h : p*q*t ≤ e) : t ≤ e/(m*m) := by
  apply (le_div_iff₀ (mul_pos hm hm)).mpr
  rw [mul_comm]
  exact (mul_le_mul_of_nonneg_right (mul_le_mul hp hq hm.le (hm.le.trans hp)) ht).trans h

#print axioms signTest
#print axioms productEntry
#print axioms oneRow
end ResponseMixture
