import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.GCongr
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CappedTilt

/-- Normalized by the cap, x is the omitted product and y is the full product.
The derivative loss has a fixed sign for either sign of the local score. -/
theorem derivativeLoss (s t x y : ℝ) (ht : 0 ≤ t) (hx : 0 ≤ x)
    (hy : y = (1+t*s)*x) (hs : |t*s| ≤ 1/2) :
    let z := s*x/(1+x)^2 - s*x/(1+y)^2
    0 ≤ z ∧ z ≤ 12*t*s^2*(y/(1+y))^2 := by
  have hl : x ≤ 2*y := by nlinarith [mul_le_mul_of_nonneg_right (abs_le.mp hs).1 hx]
  have hu : y ≤ 2*x := by nlinarith [mul_le_mul_of_nonneg_right (abs_le.mp hs).2 hx]
  have hp : 0 ≤ y := by linarith
  have a : 0 < 1+x := by linarith
  have b : 0 < 1+y := by linarith
  have fact : s*x/(1+x)^2 - s*x/(1+y)^2 =
      t*s^2*(x/(1+y))^2*((2+x+y)/(1+x)^2) := by
    field_simp
    rw [hy]
    ring
  dsimp
  rw [fact]
  constructor
  · positivity
  have bound : (2+x+y)/(1+x)^2 ≤ 3 := by
    apply (div_le_iff₀ (by positivity : 0 < (1+x)^2)).mpr
    nlinarith [sq_nonneg x]
  calc
    _ ≤ t*s^2*(2*y/(1+y))^2*3 := by gcongr
    _ = _ := by ring

/-- The twice-capped first moment controls the square of the capped product. -/
theorem transfer (u v k : ℝ) (hu : 0 ≤ u) (hv : 0 ≤ v)
    (hk : 1 ≤ k) (h : u^2 ≤ k*v) :
    (u/(1+u))^2 ≤ k*(v/(1+v)) := by
  have a : 0 < 1+u := by linarith
  have b : 0 < 1+v := by linarith
  rw [div_pow, ← mul_div_assoc, div_le_div_iff₀ (pow_pos a 2) b]
  have h1 : 0 ≤ k := by linarith
  nlinarith [mul_le_mul_of_nonneg_right hk (show 0 ≤ u^2*v by positivity),
    mul_nonneg hu (show 0 ≤ k*v by positivity)]

#print axioms derivativeLoss
#print axioms transfer
end CappedTilt
