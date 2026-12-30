import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace TestBoxes

/-- The score of a subbox cannot exceed the maximum. The weights can
    be any positive powers of the two volumes. -/
theorem conditional {mass sub weight smaller : ℝ} (hm : 0 < mass)
    (h : 0 < weight) (k : 0 < smaller)
    (optimal : sub / smaller ≤ mass / weight) :
    sub / mass ≤ smaller / weight := by
  apply (div_le_div_iff₀ hm h).mpr
  simpa only [mul_comm smaller mass] using (div_le_div_iff₀ k h).mp optimal

/-- The maximum score dominates the density on the full domain. -/
theorem retained {density mass volume weight : ℝ} (h : 0 < weight)
    (whole : density ≤ mass / weight) (cap : mass ≤ volume) :
    density ≤ volume / weight :=
  whole.trans (div_le_div_of_nonneg_right cap h.le)

/-- Product of side densities controls the volume above one half. -/
theorem twoSides (a b : ℝ) (ha : a ≤ 1) (hb : b ≤ 1) :
    a + b ≤ 1 + a*b := by nlinarith [mul_nonneg (sub_nonneg.mpr ha) (sub_nonneg.mpr hb)]

/-- Both projections contain every pair at which the row is used. -/
theorem hits (a b x y c : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : c ≤ x*y) :
    4*(a*b*c) ≤ (a*x+b*y)^2 := by
  calc
    _ ≤ 4*(a*b*(x*y)) := by
      exact mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left hc (mul_nonneg ha hb))
        (by norm_num)
    _ ≤ _ := by nlinarith [sq_nonneg (a*x-b*y)]

/-- A correlated choice costs at most one reciprocal exponential rate
    per physical row. -/
theorem survival (t u q : ℝ) (ht : 0 < t) (hu : 0 ≤ u)
    (miss : q ≤ Real.exp (-(t*u))) : q*u ≤ 1/(Real.exp 1*t) := by
  have e := Real.add_one_le_exp (t*u-1)
  have f : t*u ≤ Real.exp (t*u-1) := by linarith
  have w := mul_le_mul_of_nonneg_left f (Real.exp_pos (-(t*u))).le
  rw [← Real.exp_add, show -(t*u)+(t*u-1) = -1 by ring, Real.exp_neg 1] at w
  apply (le_div_iff₀ (mul_pos (Real.exp_pos 1) ht)).mpr
  have v := mul_le_mul_of_nonneg_right w (Real.exp_pos 1).le
  rw [inv_mul_cancel₀ (Real.exp_pos 1).ne'] at v
  calc
    _ ≤ Real.exp (-(t*u))*u*(Real.exp 1*t) := by
      exact mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right miss hu)
        (mul_pos (Real.exp_pos 1) ht).le
    _ = Real.exp (-(t*u))*(t*u)*Real.exp 1 := by ring
    _ ≤ _ := v

/-- Exact tuning of the box exponent, with P² useful labels and L²
    bits lost to the list. -/
theorem tuning (P L : ℝ) (h : 0 < P) (k : 0 < L) :
    (1-L/P)*(P^2-L^2/(L/P)) = (P-L)^2 := by
  have hp := h.ne'
  have hl := k.ne'
  field_simp
  ring

/-- Any collection of at most N linear pieces with a fixed menu of
    scalar slopes misses an affine target with a different slope on
    one point of N+1 sufficiently separated samples. -/
theorem twoSamples (s u a b x y e : ℝ)
    (h : |(s*x+a)-(u*x+b)| ≤ e) (k : |(s*y+a)-(u*y+b)| ≤ e) :
    |(s-u)*(x-y)| ≤ 2*e := by
  rw [abs_le] at *
  constructor <;> nlinarith [h.1,h.2,k.1,k.2]

#print axioms conditional
#print axioms retained
#print axioms twoSides
#print axioms hits
#print axioms survival
#print axioms tuning
#print axioms twoSamples
end TestBoxes
