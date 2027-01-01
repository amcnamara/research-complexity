import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-! Exact comparisons underlying the approximate word order. -/
namespace GroupRatio

/-- Neighboring vertices of the hyperbolic chain: at a knot whose
    coordinate is z, a move to βz cannot help. -/
theorem right (β z x y : ℝ) (hb : 1 < β)
    (cmp : β*x + β*z^2*y ≤ x + β^2*z^2*y) :
    x ≤ β*z^2*y := by
  have h : 0 ≤ (β-1)*(β*z^2*y-x) := by linarith
  exact sub_nonneg.mp (nonneg_of_mul_nonneg_right h (sub_pos.mpr hb))

theorem left (β z x y : ℝ) (hb : 1 < β)
    (cmp : β*x + β*z^2*y ≤ β^2*x + z^2*y) :
    z^2*y ≤ β*x := by
  have h : 0 ≤ (β-1)*(β*x-z^2*y) := by linarith
  exact sub_nonneg.mp (nonneg_of_mul_nonneg_right h (sub_pos.mpr hb))

/-- A gap after an occupied block makes the entire tail small. -/
theorem tail (δ η endVal nextVal size lead rem : ℝ) (hd : 0 ≤ δ)
    (gap : size*nextVal ≤ δ*η*endVal) (occ : η*endVal ≤ lead)
    (small : rem ≤ size*nextVal) : rem ≤ δ*lead := by
  exact small.trans (gap.trans (by rw [mul_assoc]; exact mul_le_mul_of_nonneg_left occ hd))

/-- Within one block, the order of the common scores is good for every
    row, including rows where the block vanishes. -/
theorem within (δ s x y u v total : ℝ) (hd : 0 ≤ δ)
    (hs : 0 ≤ s) (cmp : x ≤ y)
    (up : u ≤ (1+δ)*s*x) (lo : s*y ≤ (1+δ)*v)
    (rem : total ≤ (1+δ)*u) : total ≤ (1+δ)^3*v := by
  have h : 0 ≤ 1+δ := by linarith
  calc
    total ≤ (1+δ)*((1+δ)*s*x) := rem.trans (mul_le_mul_of_nonneg_left up h)
    _ = (1+δ)^2*(s*x) := by ring
    _ ≤ (1+δ)^2*((1+δ)*v) :=
      mul_le_mul_of_nonneg_left ((mul_le_mul_of_nonneg_left cmp hs).trans lo) (sq_nonneg _)
    _ = _ := by ring

/-- For a small enough mesh and additive error the total hit gap stays
    positive, even for a mean hit hypothesis. -/
theorem gap (δ ε : ℝ) (hd : 0 ≤ δ) (h : 16*δ ≤ ε) (he : ε ≤ 1) :
    (1+δ)^3*(1-ε)+δ ≤ 1-ε/2 := by
  have e : δ ≤ 1 := by linarith
  have s : δ^2 ≤ δ := by nlinarith
  have t : δ^3 ≤ δ := by nlinarith [mul_le_mul_of_nonneg_right s hd]
  have a : (1+δ)^3 ≤ 1+7*δ := by nlinarith
  nlinarith [mul_le_mul_of_nonneg_right a (sub_nonneg.mpr he),
    mul_nonneg hd (show 0 ≤ ε by linarith)]

#print axioms right
#print axioms left
#print axioms tail
#print axioms within
#print axioms gap
end GroupRatio
