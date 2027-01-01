import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.Ring.Abs
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace Anchors

/-- The selector residual is integral on selector words. -/
theorem selector (d p e : ℝ) (he : 0 < e) (upper : e < p)
    (gap : d < 0 ∨ p ≤ d) : 0 < d * (d - p + e) := by
  rcases gap with neg | pos
  · exact mul_pos_of_neg_of_neg neg (by linarith)
  · exact mul_pos (by linarith) (by linarith)

/-- Remainder on modes with nonzero selector penalty. -/
theorem offMode (u r b : ℝ) (hp : 1 ≤ u) (hb : 0 ≤ b) (hr : -b ≤ r) :
    0 < r + (b+1)*u := by
  nlinarith

theorem baseMode (d p r s : ℝ) (hd : d = p) (hp : 0 < p) (same : r = s) :
    r - d / p * s = 0 := by
  rw [hd, div_self hp.ne', one_mul, same, sub_self]

theorem anchorMode (d p r s : ℝ) (hd : d = 0) :
    r - d / p * s = r := by
  rw [hd, zero_div, zero_mul, sub_zero]

/-- Extend an arbitrary quadratic reading with prescribed zeros. -/
theorem reading (u v w d p : ℝ) (hd : d = p) (hp : 0 < p) (hv : v = w) :
    u - v + d / p * w = u := by
  rw [hd, div_self hp.ne', one_mul, hv, sub_add_cancel]

/-- Missing the mixed coefficient on a free square forces both extra words. -/
theorem square (x y z t : ℝ) (flat : x+t = y+z) (h₁ : x = 0) (h₂ : t = 0)
    (hy : 0 ≤ y) (hz : 0 ≤ z) : y = 0 ∧ z = 0 := by
  constructor <;> linarith

def clip (a x : ℝ) := min a (max (-a) x)
def part (a b x : ℝ) := clip a (x+b) - clip a b

theorem outside (b x : ℝ) : part 0 b x = 0 := by
  unfold part clip
  rw [neg_zero, min_eq_left (le_max_left _ _), min_eq_left (le_max_left _ _),
      sub_self]

theorem inside (a b x : ℝ) (h : |x+b| < a) (g : |b| < a) : part a b x = x := by
  obtain ⟨h₁,h₂⟩ := abs_lt.mp h
  obtain ⟨g₁,g₂⟩ := abs_lt.mp g
  unfold part clip
  rw [max_eq_right h₁.le, max_eq_right g₁.le, min_eq_right h₂.le,
      min_eq_right g₂.le, add_sub_cancel_right]

/-- Off a selected cone even the intermediate maximum is locally linear. -/
theorem inactive (x y : ℝ) (hx : x ≠ 0)
    (near : |y-x| < |x|) : max (-(0:ℝ)) y = if x < 0 then 0 else y := by
  rw [neg_zero]
  rcases lt_or_gt_of_ne hx with h | h
  · rw [abs_of_neg h] at near
    rw [if_pos h, max_eq_left (by linarith [(abs_lt.mp near).2] : y ≤ 0)]
  · rw [abs_of_pos h] at near
    rw [if_neg (not_lt.mpr h.le), max_eq_right (by linarith [(abs_lt.mp near).1] : 0 ≤ y)]

theorem bound (a b x : ℝ) (ha : 0 ≤ a) : |part a b x| ≤ 2*a := by
  have lo (u : ℝ) : -a ≤ clip a u :=
    le_min (by linarith) (le_max_left _ _)
  have hi (u : ℝ) : clip a u ≤ a := min_le_left _ _
  unfold part
  exact abs_le.mpr ⟨by linarith [lo (x+b), hi b], by linarith [lo b, hi (x+b)]⟩

theorem inner (w s : ℝ) (h : 0 < max 0 (s - max 0 w / 2)) :
    w/2 < s := by
  have : 0 < s - max 0 w / 2 := by
    by_contra! he
    rw [max_eq_left he] at h
    exact lt_irrefl _ h
  linarith [le_max_right (0:ℝ) w]

theorem spare (gap a h p c : ℝ) (hg : 0 ≤ gap) (ha : 0 < a)
    (hh : h ≤ c*a) (hp : c < p) : 0 < gap - h + p*a := by
  nlinarith

theorem onFlat (w a q : ℝ) : w - w + a*q = a*q := by ring

#print axioms selector
#print axioms offMode
#print axioms baseMode
#print axioms anchorMode
#print axioms reading
#print axioms square
#print axioms outside
#print axioms inside
#print axioms inactive
#print axioms bound
#print axioms inner
#print axioms spare
#print axioms onFlat

end Anchors
