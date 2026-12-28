import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace FullGain

noncomputable def value (l r : ℝ) := l*r/(l+r)

theorem identity (l r a : ℝ) (hl : 0 < l) (hr : 0 < r) (ha : 0 < a) :
    value l r - a * value l (r/a) = r*(1-a)/((1+r/l)*(1+a*l/r)) := by
  unfold value
  field_simp
  ring

theorem selected_scale (l r a : ℝ) (hr : 0 < r) (ha : 0 < a)
    (half : a ≤ 1/2) (lo : r ≤ l) (hi : l ≤ r/a) :
    r/8 ≤ value l r - a * value l (r/a) := by
  have hl := hr.trans_le lo
  rw [identity l r a hl hr ha, div_le_div_iff₀ (by norm_num) (by positivity)]
  have b : 1 + r/l ≤ 2 := by linarith [div_le_one_of_le₀ lo hl.le]
  have c : 1 + a*l/r ≤ 2 := by
    have d : a*l ≤ r := by simpa [mul_comm] using (le_div_iff₀ ha).mp hi
    linarith [div_le_one_of_le₀ d hr.le]
  have e := mul_le_mul b c (by positivity) (by norm_num)
  nlinarith [mul_le_mul_of_nonneg_left e hr.le,
    mul_le_mul_of_nonneg_left half hr.le]

#print axioms selected_scale
end FullGain
