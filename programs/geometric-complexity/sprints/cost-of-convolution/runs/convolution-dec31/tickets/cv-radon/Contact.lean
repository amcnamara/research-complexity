import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace RadonContact

open scoped RealInnerProductSpace

variable {E F : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    [NormedAddCommGroup F] [NormedSpace ℝ F]

/-- The two radii need not be comparable. -/
theorem radii {x y : E} (hx : ‖x‖ = 1) (hy : ‖y‖ = 1) {a b : ℝ}
    (ha : 0 ≤ a) (hb : 0 ≤ b) :
    a * ‖x - y‖ ≤ 2 * ‖a • x - b • y‖ := by
  have h := abs_norm_sub_norm_le (a • x) (b • y)
  rw [norm_smul, norm_smul b y, Real.norm_of_nonneg ha, Real.norm_of_nonneg hb,
    hx, hy, mul_one, mul_one] at h
  have h' := norm_sub_le (a • x - b • y) ((a - b) • y)
  rw [norm_smul, Real.norm_eq_abs, hy, mul_one] at h'
  rw [show a • x - b • y - (a - b) • y = a • (x - y) by
    rw [sub_smul, smul_sub]; abel, norm_smul, Real.norm_of_nonneg ha] at h'
  linarith

/-- A lower bound on a linear map on the tangent space and an upper
    bound at x imply a separation bound for normalized images. -/
theorem directions (A : E →ₗ[ℝ] F) {c C : ℝ} (hc : 0 ≤ c)
    (lower : ∀ v, c * ‖v‖ ≤ ‖A v‖)
    {x y : E} (hx : ‖x‖ = 1) (hy : ‖y‖ = 1)
    {u v : F} {a b : ℝ} (ha : 0 ≤ a) (hb : 0 < b) (bound : a ≤ C)
    (ax : A x = a • u) (ay : A y = b • v) :
    c * ‖x - y‖ ≤ 2 * C * ‖u - v‖ := by
  have h := lower (b • x - a • y)
  rw [map_sub, map_smul, map_smul, ax, ay, smul_smul, smul_smul, mul_comm a b,
    ← smul_sub, norm_smul, Real.norm_of_nonneg (mul_nonneg hb.le ha)] at h
  apply le_of_mul_le_mul_left _ hb
  calc
    _ = c * (b * ‖x - y‖) := by ring
    _ ≤ c * (2 * ‖b • x - a • y‖) :=
      mul_le_mul_of_nonneg_left (radii hx hy hb.le ha) hc
    _ ≤ 2 * (b * a * ‖u - v‖) := by linarith only [h]
    _ ≤ 2 * (b * C * ‖u - v‖) := by
      exact mul_le_mul_of_nonneg_left
        (mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left bound hb.le)
          (norm_nonneg _)) (by norm_num)
    _ = _ := by ring

/-- A single point of a unit ball cannot meet two far-apart high supports. -/
theorem common {G : Type*} [NormedAddCommGroup G] [InnerProductSpace ℝ G]
    {x y z : G} {w e : ℝ} (hx : ‖x‖ = 1) (hy : ‖y‖ = 1) (hz : ‖z‖ ≤ 1)
    (hw : 0 ≤ w) (approx : 1 - e ≤ w ^ 2)
    (first : w ≤ ⟪x, z⟫) (second : w ≤ ⟪y, z⟫) :
    ‖x - y‖ ^ 2 ≤ 4 * e := by
  have h := real_inner_le_norm (x + y) z
  rw [inner_add_left] at h
  have h₁ : 2 * w ≤ ‖x + y‖ := by
    linarith only [first, second, h, mul_le_mul_of_nonneg_left hz (norm_nonneg (x + y))]
  have h₂ := parallelogram_law_with_norm ℝ x y
  rw [hx, hy] at h₂
  nlinarith only [h₂, approx, pow_le_pow_left₀ (by linarith : 0 ≤ 2 * w) h₁ 2]

#print axioms radii
#print axioms directions
#print axioms common

end RadonContact
