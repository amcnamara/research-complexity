import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace GapWall

/-- Restricting to a two-coordinate minor bounds either of the two slopes.
    Swap the chords for the second slope. -/
theorem minor {u v x y a b L : ℝ}
    (det : 1 ≤ |u * y - v * x|) (hx : |x| ≤ 1) (hy : |y| ≤ 1)
    (p : |a * u + b * x| ≤ L) (q : |a * v + b * y| ≤ L) :
    |a| ≤ 2 * L := by
  have h₁ : |(a * u + b * x) * y| ≤ L := by
    rw [abs_mul]
    exact (mul_le_of_le_one_right (abs_nonneg _) hy).trans p
  have h₂ : |(a * v + b * y) * x| ≤ L := by
    rw [abs_mul]
    exact (mul_le_of_le_one_right (abs_nonneg _) hx).trans q
  calc
    |a| ≤ |a| * |u * y - v * x| := le_mul_of_one_le_right (abs_nonneg _) det
    _ = |(a * u + b * x) * y - (a * v + b * y) * x| := by
      rw [← abs_mul]
      congr 1
      ring
    _ ≤ _ := by
      rw [abs_le] at h₁ h₂ ⊢
      constructor <;> linarith only [h₁, h₂]

/-- The errors of a comparison at the two ends of a wall chord, on
    both incident cones, suffice. No derivative bound is a premise. -/
theorem wall {u₁ u₂ v₁ v₂ f₁ f₂ e : ℝ} (he : 0 ≤ e)
    (p : |u₁ - f₁| ≤ 12 * e * 35) (q : |u₂ - f₂| ≤ 12 * e * 35)
    (r : |v₁ - f₁| ≤ 12 * e * 35) (s : |v₂ - f₂| ≤ 12 * e * 35) :
    |(u₁ - u₂) - (v₁ - v₂)| ≤ 2048 * e := by
  rw [abs_le] at p q r s ⊢
  constructor <;> linarith

/-- Transfer the two calibrated gaps to the two signed coefficients.
    Use once per orientation, with target zero or one. -/
theorem calibration {s t st ms mt mst a goal E : ℝ}
    (ps : |s - ms| ≤ 5 * E) (pt : |t - mt| ≤ 5 * E) (pst : |st - mst| ≤ 8 * E)
    (fixed : s + t - st = goal) (model : ms + mt - mst = a) :
    |a - goal| ≤ 18 * E := by
  rw [abs_le] at ps pt pst ⊢
  constructor <;> linarith

#print axioms minor
#print axioms wall
#print axioms calibration

end GapWall
