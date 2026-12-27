import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace StrictGram

/-- Both entries of each rectified pair are nonnegative. -/
noncomputable def pos (x : ℝ) : ℝ := (|x| + x) / 2

theorem pos_nonneg (x : ℝ) : 0 ≤ pos x := by
  unfold pos
  linarith [neg_le_abs x]

theorem splitCost (x p : ℝ) :
    |x| * |p| - x * p = 2 * pos x * pos (-p) + 2 * pos (-x) * pos p := by
  simp only [pos, abs_neg]
  ring

theorem rotation (v : ℝ) :
    ((1 - v^2) / (1 + v^2))^2 + (2*v / (1 + v^2))^2 = 1 := by
  have hd : 0 < 1 + v^2 := by positivity
  field_simp
  ring

/-- A paired update adds exactly the cost of one signed fold. -/
theorem update (c b x y p q : ℝ) (h : c^2 + b^2 = 1) :
    (c*x+b*y)*(c*p+b*q) + |-b*x+c*y| * |-b*p+c*q| - (x*p+y*q) =
      2 * pos (-b*x+c*y) * pos (-(-b*p+c*q)) +
      2 * pos (-(-b*x+c*y)) * pos (-b*p+c*q) := by
  rw [← splitCost]
  linear_combination (x*p+y*q)*h

theorem terminal (r s p q t : ℝ) :
    r*(p+t*q) - (r*p+s*q) = (t*r-s)*q := by ring

theorem terminalNonneg (r s q t : ℝ) (hr : s ≤ t*r) (hq : 0 ≤ q) :
    0 ≤ (t*r-s)*q := mul_nonneg (sub_nonneg.mpr hr) hq

theorem root (h r p c d : ℝ) :
    (r*p-c) + ((h-r)*p + (1-d-h*p)) = 1-d-c := by ring

/-- Squared-length bound used on the inverse side of the change of coordinates. -/
theorem reciprocal (v : ℝ) (hu : v ≤ 1/8) :
    1 / (1-v)^2 ≤ 1 + 2*v + 4*v^2 := by
  have hp : 0 < 1-v := by linarith
  apply (div_le_iff₀ (pow_pos hp 2)).mpr
  have hs : 0 ≤ 1 - 6*v + 4*v^2 := by nlinarith [sq_nonneg v]
  nlinarith only [mul_nonneg (sq_nonneg v) hs]

theorem tilt (m : ℝ) :
    1 - 2*(m/8)*m + 4*(m/8)^2 ≤ 1 - m^2/8 := by
  nlinarith [sq_nonneg m]

theorem dyadicRoom (e : ℝ) (he : 0 ≤ e) :
    (1+e/8)^2*(1-e) ≤ 1-e/2 := by
  nlinarith [sq_nonneg e, mul_nonneg he (sq_nonneg e)]

/-- The same normalized score bound cannot hold on a matching moment pair.
The coordinates can be the entries of the outer products or Walsh masks. -/
theorem matching {X Y K : Type} [Fintype X] [Fintype Y] [Fintype K]
    (p : X → ℝ) (q : Y → ℝ) (u : X → K → ℝ) (v : Y → K → ℝ)
    (w : K → ℝ)
    (matchMoments : ∀ k, ∑ x, p x * u x k = ∑ y, q y * v y k)
    (left : 0 < ∑ x, p x * ∑ k, u x k * w k)
    (right : (∑ y, q y * ∑ k, v y k * w k) < 0) : False := by
  have h : ∑ x, p x * ∑ k, u x k * w k =
      ∑ y, q y * ∑ k, v y k * w k := by
    simp only [Finset.mul_sum, ← mul_assoc]
    conv_lhs => rw [Finset.sum_comm]
    conv_rhs => rw [Finset.sum_comm]
    simp only [← Finset.sum_mul, matchMoments]
  linarith

#print axioms pos_nonneg
#print axioms splitCost
#print axioms rotation
#print axioms update
#print axioms terminal
#print axioms terminalNonneg
#print axioms root
#print axioms reciprocal
#print axioms tilt
#print axioms dyadicRoom
#print axioms matching
end StrictGram
