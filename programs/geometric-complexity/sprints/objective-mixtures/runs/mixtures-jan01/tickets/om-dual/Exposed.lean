import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MixtureExposed

/-- A single middle choice in a triangle at the active knot. -/
theorem middle (x b : ℝ) :
    |x|-b ≤ max |x| b - b ∧ 0 ≤ max |x| b - b :=
  ⟨by linarith [le_max_left |x| b], sub_nonneg.mpr (le_max_right _ _)⟩

/-- At the trigger the middle loses by precisely -b. When b is positive
the same choice wins strictly against both other points. -/
theorem switch (b : ℝ) :
    (b < 0 → max |(0:ℝ)| b - b = -b) ∧
    (0 < b → |(0:ℝ)| < b) := by
  simp only [abs_zero]
  exact ⟨fun h => by rw [max_eq_left h.le, zero_sub], id⟩

theorem unmarked_knot (M s j b : ℝ) (hm : 1 ≤ M) (hs : s < 1/4)
    (hj : 1/2 ≤ j) (hb : b ≤ 1/8) :
    b < M*((1-s)*j) ∧ 0 < M*((1-s)*j) := by
  have h : 3/8 < (1-s)*j := by
    nlinarith [mul_nonneg (show 0 ≤ 1-s-3/4 by linarith) (sub_nonneg.mpr hj)]
  have hx : 3/8 < M*((1-s)*j) := by
    nlinarith [mul_nonneg (sub_nonneg.mpr hm) (show 0 ≤ (1-s)*j by linarith)]
  constructor <;> linarith

/-- The local contribution to the target from all slopes is w.
U is the sum of the absolute deviations and T the new translation loss. -/
theorem payment (s g d e T M U w : ℝ) :
    (1-s)*(g+d+e) + (M*U+w) + (T-M*U-d+s/2) +
      (s*(1/2+d)-(1-s)*e) = (1-s)*g+s+w+T := by ring

theorem repair (s g d T M U w : ℝ) :
    (1-s)*g + (M*U+w) + (T-M*U-d+s/2) + (s/2+d) =
      (1-s)*g+s+w+T := by ring

theorem clipping (s d e T : ℝ) (hs : 0 ≤ s) (he : 0 < e)
    (hd : 2*e ≤ d) (ht : d-s/2 ≤ T)
    (hc : s*(1/2+d)-(1-s)*e < 0) :
    d/2 < T ∧ -(s*(1/2+d)-(1-s)*e) ≤ e := by
  have h1 := mul_nonneg hs he.le
  have h2 := mul_nonneg hs (show 0 ≤ d by linarith)
  constructor <;> linarith

#print axioms middle
#print axioms switch
#print axioms unmarked_knot
#print axioms payment
#print axioms repair
#print axioms clipping

end MixtureExposed
