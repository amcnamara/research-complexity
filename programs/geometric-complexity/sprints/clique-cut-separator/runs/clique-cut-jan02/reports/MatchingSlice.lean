import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MatchingSlice

/-- Filler swaps with either marker, both markers, and a marker plus one literal. -/
theorem swap (R a b f x : ℝ) (h : 3 ≤ R)
    (ha : a + (R-2)*f = 0) (hb : b + (R-2)*f = 0)
    (hab : a+b+(R-3)*f = 0) (hx : a+x+(R-3)*f = 0) :
    f = 0 ∧ a = 0 ∧ b = 0 ∧ x = 0 := by
  have hz : (R-1)*f = 0 := by linarith
  have hh : R-1 ≠ 0 := by linarith
  have hf := (mul_eq_zero.mp hz).resolve_left hh
  subst f
  simp only [mul_zero, add_zero] at ha hb hx
  exact ⟨rfl, ha, hb, by linarith⟩

/-- In the quotient by tight masks, the marker triple forces opposite
    singletons to add to the empty pattern. An outside endpoint gives
    the parallel relation for pairs. -/
theorem opposite (empty u v w uw vw : ℝ)
    (marker : empty-u-v = 0)
    (triple : empty-(u+v+w)+(uw+vw) = 0) :
    u+v = empty ∧ uw+vw = w := by
  constructor <;> linarith

/-- Contribution of one edge to a homogeneous cut loss. -/
noncomputable def entry (c b x y : ℝ) := c - b*(x+y) + x*y

theorem route (c b x y z : ℝ) :
    z*entry c b x y - z*entry c b x 0 - z*entry c b 0 y +
      z*entry c b 0 0 = z*x*y := by
  unfold entry
  ring

/-- The three prescribed hits at the origin force unit control slopes.
    A data slope consistent with both singleton zeros has magnitude at most one. -/
theorem localHits (h u v d : ℤ) (ha : 1 ≤ h+u ∧ h+u ≤ 2)
    (hb : 1 ≤ h+v ∧ h+v ≤ 2) (hc : 1 ≤ h+u+v ∧ h+u+v ≤ 2)
    (hd : 1 ≤ h+u+d ∧ h+u+d ≤ 2) (he : 1 ≤ h+v+d ∧ h+v+d ≤ 2) :
    0 ≤ h ∧ h ≤ 3 ∧ -1 ≤ u ∧ u ≤ 1 ∧ -1 ≤ v ∧ v ≤ 1 ∧
    -1 ≤ d ∧ d ≤ 1 ∧ (u ≠ v → d = 0) ∧
    (h = 0 → u = 1 ∧ v = 1 ∧ 0 ≤ d) ∧
    (h = 3 → u = -1 ∧ v = -1 ∧ d ≤ 0) := by
  omega

#print axioms swap
#print axioms opposite
#print axioms route
#print axioms localHits
end MatchingSlice
