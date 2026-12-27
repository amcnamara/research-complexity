import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! The one-scale tangent identity and the extra drop when a branch
discards an index. The variables are real, so no integral weights are
assumed in these local potential inequalities. -/

namespace ConditionalDrop

noncomputable def val (l r : ℝ) := l*r/(l+r)
noncomputable def slope (l r : ℝ) := l^2/(l+r)^2
noncomputable def gap (l r : ℝ) := l*r^2/(l+r)^2

lemma tangent (l r z : ℝ) (hl : 0 < l) (hr : 0 ≤ r) (hz : 0 ≤ z) :
    val l z ≤ gap l r + slope l r * z := by
  have eq : gap l r + slope l r * z - val l z =
      l^2 * (z-r)^2 / ((l+r)^2 * (l+z)) := by
    unfold val gap slope
    field_simp
    ring
  exact sub_nonneg.mp (eq.symm ▸ (by positivity :
    0 ≤ l^2 * (z-r)^2 / ((l+r)^2 * (l+z))))

lemma exact_at (l r : ℝ) (hl : 0 < l) (hr : 0 ≤ r) :
    gap l r + slope l r * r = val l r := by
  unfold val gap slope
  field_simp
  ring

theorem conditional (l r a s t : ℝ) (hl : 0 < l) (hr : 0 ≤ r)
    (ha : 0 ≤ a) (hu : a ≤ 1) (hs : 0 ≤ s) (ht : 0 ≤ t)
    (mix : a*s+(1-a)*t = r) :
    a * val l s + (1-a) * val l t ≤ val l r := by
  have h₁ := mul_le_mul_of_nonneg_left (tangent l r s hl hr hs) ha
  have h₂ := mul_le_mul_of_nonneg_left (tangent l r t hl hr ht)
    (sub_nonneg.mpr hu)
  linarith only [h₁, h₂, congrArg (fun x : ℝ => slope l r * x) mix,
    exact_at l r hl hr]

theorem discarded (l r a s : ℝ) (hl : 0 < l) (hr : 0 ≤ r)
    (ha : 0 ≤ a) (hs : 0 ≤ s) (mix : a*s = r) :
    (1-a) * gap l r ≤ val l r - a * val l s := by
  have h₁ := mul_le_mul_of_nonneg_left (tangent l r s hl hr hs) ha
  linarith only [h₁, congrArg (fun x : ℝ => slope l r * x) mix,
    exact_at l r hl hr]

theorem at_scale (l r : ℝ) (hr : 0 < r) (lo : r ≤ l) (hi : l ≤ 2*r) :
    r/9 ≤ gap l r := by
  have hl := hr.trans_le lo
  unfold gap
  rw [div_le_div_iff₀ (by norm_num) (by positivity)]
  have h := pow_le_pow_left₀ (by positivity : 0 ≤ l + r)
    (show l + r ≤ 3*r by linarith) 2
  nlinarith [mul_le_mul_of_nonneg_left h hr.le,
    mul_le_mul_of_nonneg_right lo (sq_nonneg r)]

#print axioms conditional
#print axioms discarded
#print axioms at_scale
end ConditionalDrop
