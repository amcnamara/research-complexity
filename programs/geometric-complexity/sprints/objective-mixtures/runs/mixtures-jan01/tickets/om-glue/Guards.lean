import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MixtureGuards

/-- The same two nonnegative row entries apply to two independent
    column readings. Equal entries pay no forced extra cost. -/
theorem comparator (x y a b : ℝ) :
    min x y * min a b + max x y * max a b - (x*a + y*b) =
      max (x-y) 0 * max (b-a) 0 + max (y-x) 0 * max (a-b) 0 := by
  rcases le_total x y with hx | hx <;> rcases le_total a b with ha | ha
  · rw [min_eq_left hx, min_eq_left ha, max_eq_right hx, max_eq_right ha,
        max_eq_right (sub_nonpos.mpr hx), max_eq_right (sub_nonpos.mpr ha)]
    ring
  · rw [min_eq_left hx, min_eq_right ha, max_eq_right hx, max_eq_left ha,
        max_eq_right (sub_nonpos.mpr hx), max_eq_left (sub_nonneg.mpr hx),
        max_eq_left (sub_nonneg.mpr ha)]
    ring
  · rw [min_eq_right hx, min_eq_left ha, max_eq_left hx, max_eq_right ha,
        max_eq_left (sub_nonneg.mpr hx), max_eq_left (sub_nonneg.mpr ha),
        max_eq_right (sub_nonpos.mpr hx)]
    ring
  · rw [min_eq_right hx, min_eq_right ha, max_eq_left hx, max_eq_left ha,
        max_eq_right (sub_nonpos.mpr hx), max_eq_right (sub_nonpos.mpr ha)]
    ring

noncomputable def g (x : ℝ) := (x-1)*(x-2)/2

theorem single_mode (u b x : ℝ) (hu : u*u = u) (hb : b*b = b) (hx : x*x = x) :
    g (1+u+b-x) = u*b + (1-u)*x - b*x := by
  unfold g
  nlinarith

theorem staircase (p q l r x y : ℝ) :
    x + y - p*q = (x-l) + (y-r) +
      ((l + p*(p-1)/2) + (r + q*(q-1)/2) - (p+q)*(p+q-1)/2) := by
  ring

/-- Single inclusion 1/2, pair inclusion z among t selectors. -/
theorem pair_probability (t z : ℝ) (ht : 10 ≤ t)
    (hz : 4*(t-1)*z = t-2) : 2/9 ≤ z := by
  by_contra! hn
  nlinarith [mul_pos (show 0 < t-1 by linarith) (sub_pos.mpr hn)]

theorem guard_lower (s a z : ℝ) (hs : 2 ≤ s) (hz : 2/9 ≤ z)
    (ha : 0 ≤ a) (haa : 0 ≤ a*(a-1)) :
    s+1 ≤ 32*(1-s/2 + z*s*(s-1)/2 + a*(s/2-1) + a*(a-1)/2) := by
  have h := mul_nonneg (sub_nonneg.mpr hz)
    (mul_nonneg (show 0 ≤ s by linarith) (show 0 ≤ s-1 by linarith))
  have h' := mul_nonneg ha (show 0 ≤ s/2-1 by linarith)
  linarith [sq_nonneg (64*s-185)]

theorem multiple_modes (g₀ s selected banks pairs : ℝ) :
    32*g₀ + 1 - selected - banks + pairs =
      (32*g₀-s-1) + (s-selected) + (2-banks) + pairs := by
  ring

theorem reversed_prefix (u b x : ℝ) :
    g (1+(1-u)+(1-b)-(1-x)) = g (1+u+b-x) := by
  unfold g
  ring

#print axioms comparator
#print axioms single_mode
#print axioms staircase
#print axioms pair_probability
#print axioms guard_lower
#print axioms multiple_modes
#print axioms reversed_prefix
end MixtureGuards
