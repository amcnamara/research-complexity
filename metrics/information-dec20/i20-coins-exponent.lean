import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace PrivateExponent

/-- Inside the extended mask use W on a buffer reveal and V otherwise.
The effective reveal weight L may be signed. -/
theorem inside (v w r b t : ℝ) (hr : 0 < r) (ht : 0 < t) :
    (1-b/t)*v + (b/t)*w =
      (1-r/t)*v + (r/t)*((b/r)*w - ((b-r)/r)*v) := by
  field_simp
  ring

/-- Normalization after removing the negative part dominates the old
mixture divided by one plus the removed mass, coordinate by coordinate. -/
theorem repair {a v l e : ℝ} (ha : 0 ≤ a) (ha' : a ≤ 1)
    (hv : 0 ≤ v) (he : 0 ≤ e) :
    ((1-a)*v+a*l)/(1+e) ≤ (1-a)*v + a*(max l 0/(1+e)) := by
  have h := mul_nonneg (mul_nonneg (sub_nonneg.mpr ha') hv) he
  have k := mul_le_mul_of_nonneg_left (le_max_left l 0) ha
  have hp : 0 < 1+e := by linarith
  field_simp
  apply div_le_div_of_nonneg_right _ hp.le
  linarith

/-- Inverse of z_s at u, with a uniform Lipschitz estimate. -/
theorem shift {s b u : ℝ} (hs : 1/3 ≤ s) (hb : s ≤ b)
    (hu : 0 ≤ u) (hv : u ≤ 1) :
    b/(b+(1-b)*u) - s/(s+(1-s)*u) ≤ 9*(b-s) := by
  have h1 : 1/3 ≤ b+(1-b)*u := by nlinarith
  have h2 : 1/3 ≤ s+(1-s)*u := by nlinarith
  have hp : 0 < b+(1-b)*u := by linarith
  have hq : 0 < s+(1-s)*u := by linarith
  have h3 := mul_le_mul h1 h2 (by norm_num) hp.le
  have h4 := mul_le_mul_of_nonneg_left
    (show u ≤ 9*(b+(1-b)*u)*(s+(1-s)*u) by nlinarith) (sub_nonneg.mpr hb)
  field_simp
  rw [div_le_iff₀ (mul_pos hp hq)]
  linarith

#print axioms inside
#print axioms repair
#print axioms shift
end PrivateExponent
