import Mathlib.Tactic.LinearCombination
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace ActiveLayers

/-- Coordinates (x,y) are the two likelihood ratios, with
    r = d / b and s = c / b. -/
theorem right_endpoint (x y r s g : ℝ)
    (hx : x < r) (mean : g*x + (1-g)*y = 1)
    (budget : g*(r-x) = s) :
    y = 1 + s*(1 + (y-r)/(r-x)) := by
  have h := sub_pos.mpr hx
  field_simp
  linear_combination (r-x)*mean + (y-x)*budget

/-- The normalized gap ratio in terms of the positive log ratio u.
    Input e denotes exp u, m denotes 1/b+k. -/
theorem ratio (a b u e m : ℝ)
    (ha : 0 < a) (hu : 0 < u) (hm : 0 < m)
    (x : a*u = m*(u-1+1/e))
    (y : b*u = m*(e-1-u)) :
    b/a = (e-1-u)/(u-1+1/e) := by
  have h : 0 < u-1+1/e := pos_of_mul_pos_right
    (x ▸ mul_pos ha hu : 0 < m*(u-1+1/e)) hm.le
  rw [div_eq_div_iff ha.ne' h.ne']
  apply mul_left_cancel₀ hm.ne'
  linear_combination a*y - b*x

/-- Weighted average of two consecutive interval ratios.
    Here e is the intervening value of the increasing integrand ratio. -/
theorem growth (A B C D e : ℝ) (hB : 0 < B) (hD : 0 < D)
    (left : A < e*B) (right : e*D < C) :
    A/B < (A+C)/(B+D) := by
  rw [div_lt_div_iff₀ hB (add_pos hB hD)]
  linarith [mul_lt_mul_of_pos_right left hD, mul_lt_mul_of_pos_right right hB]

/-- Garble the more spread likelihood ratios x,y using the
    nonrequest masses carrying desired less spread ratio z. -/
theorem projection (x z y p : ℝ) (xy : x < y) (xz : x ≤ z) (zy : z ≤ y)
    (hp : 0 ≤ p) :
    0 ≤ p * ((y-z)/(y-x)) ∧ 0 ≤ p * ((z-x)/(y-x)) ∧
    p * ((y-z)/(y-x)) + p * ((z-x)/(y-x)) = p ∧
    x * (p * ((y-z)/(y-x))) + y * (p * ((z-x)/(y-x))) = z*p := by
  have h := sub_pos.mpr xy
  exact ⟨mul_nonneg hp (div_nonneg (sub_nonneg.mpr zy) h.le),
    mul_nonneg hp (div_nonneg (sub_nonneg.mpr xz) h.le),
    by field_simp; ring, by field_simp; ring⟩

#print axioms right_endpoint
#print axioms ratio
#print axioms growth
#print axioms projection
end ActiveLayers
