import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace WeightedBand

theorem center (x y m n : ℝ) :
    x*y-m*n = (x-m)*(y-n)+m*(y-n)+(x-m)*n := by ring

theorem frozen (x y f u a b : ℝ) :
    (x+f)*y*a = (x+f-u)*y*b+(x+f-u)*y*(a-b)+u*y*a := by ring

theorem cutoff (m a e v t : ℝ) (ha : 0 ≤ a) (he : 0 < e)
    (hv : v ≤ a * (m+1)) (hm : e ≤ m) (ht : t ≤ m/2) :
    v*e^2 ≤ 4*a*(e+1)*(m-t)^2 := by
  have hp : (m+1)*e^2 ≤ (e+1)*m^2 := by
    nlinarith [mul_nonneg (show 0 ≤ m*e from mul_nonneg (by linarith) he.le)
        (sub_nonneg.mpr hm)]
  have hq : m^2 ≤ 4*(m-t)^2 := by nlinarith
  nlinarith [mul_le_mul_of_nonneg_right hv (sq_nonneg e),
    mul_le_mul_of_nonneg_left hp ha,
    mul_le_mul_of_nonneg_left hq (show 0 ≤ a*(e+1) from
      mul_nonneg ha (by linarith))]

theorem hard (z d : ℝ) (hz : |z| ≤ 1/4) (hd : 0 ≤ d)
    (h : d < |z|) (u : ℝ) (hu : u = 1 ∨ u = -1) :
    |u+z+d| ≤ 1 ↔ u*z < 0 := by
  rw [abs_le] at hz
  rw [abs_le]
  rcases hu with rfl | rfl <;> rcases le_total 0 z with j|j
  all_goals
    first | rw [abs_of_nonneg j] at h | rw [abs_of_nonpos j] at h
    constructor
    · rintro ⟨l,g⟩
      linarith
    · intro g
      constructor <;> linarith

theorem easy (z u v : ℝ) (hz : |z| ≤ 1/3)
    (hu : u = 1 ∨ u = -1) (hv : v = 1 ∨ v = -1) :
    |3/5*u+4/5*v+z| ≤ 1 ↔ u ≠ v := by
  rw [abs_le] at hz
  rw [abs_le]
  rcases hu with rfl|rfl <;> rcases hv with rfl|rfl <;> norm_num <;>
    first | constructor <;> linarith | intro h; linarith

#print axioms center
#print axioms frozen
#print axioms cutoff
#print axioms hard
#print axioms easy
end WeightedBand
