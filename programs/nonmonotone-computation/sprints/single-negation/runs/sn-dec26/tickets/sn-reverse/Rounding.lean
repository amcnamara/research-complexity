import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Local real inequalities for constrained rounding of the separator.
"diag" is the sum of curvature weights at one fractional coordinate.
"captured" is the trace of the positive part on the tangent space.
-/
namespace ReverseRounding

theorem derivative (v x : ℝ) (lo : -1/8 ≤ v) (hi : v ≤ 1/8)
    (hx : 0 ≤ x) (hu : x ≤ 1) :
    (v + 2 * v^2 * (1 - 2*x))^2 ≤ (25/16) * v^2 := by
  have h1 : 0 ≤ 1 + 2*v*(1-2*x) := by
    nlinarith [mul_nonneg (sub_nonneg.mpr lo) (sub_nonneg.mpr hu),
      mul_nonneg (sub_nonneg.mpr hi) hx]
  have h2 : 1 + 2*v*(1-2*x) ≤ 5/4 := by
    nlinarith [mul_nonneg (sub_nonneg.mpr hi) (sub_nonneg.mpr hu),
      mul_nonneg (sub_nonneg.mpr lo) hx]
  have h3 : (1 + 2*v*(1-2*x))^2 ≤ 25/16 := by
    nlinarith [mul_nonneg (sub_nonneg.mpr h2) (show 0 ≤ 5/4 + (1+2*v*(1-2*x)) by linarith)]
  rw [show v + 2*v^2*(1-2*x) = (1+2*v*(1-2*x))*v by ring, mul_pow]
  exact mul_le_mul_of_nonneg_right h3 (sq_nonneg _)

theorem traceLimit (n r k captured : ℝ)
    (dim : n - r ≤ k) (psd : 4*k ≤ captured) (bd : captured ≤ 25/16*n)
    (rn : 0 ≤ r) : n ≤ 2*r := by
  linarith

theorem exponent (H t v : ℝ) (ht : 0 ≤ t)
    (var : t*v ≤ H/32) :
    -(t*H/4) + 2*t^2*v ≤ -(3*t*H/16) := by
  nlinarith [mul_le_mul_of_nonneg_left var ht]

variable {I : Type} [Fintype I]

def dot (u v : I → ℝ) := ∑ i, u i * v i

-- Normalize the row using b before constraining its low-rank part.
-- z and t are the two changes from fractional clipping and final rounding.
theorem roundedScore (w a v e z t out : I → ℝ) (H b θ : ℝ)
    (positive : 0 < b)
    (row : ∀ i, a i = b * (v i + e i))
    (counts : ∀ i, out i = H * w i + z i + t i)
    (fixed : dot z v = 0)
    (reslow : -H/4 < dot z e) (reshigh : dot z e < H/4)
    (lastlow : -(b*H)/4 < dot t a) (lasthigh : dot t a < (b*H)/4) :
    (dot w a = θ + b/2 → H*θ < dot out a) ∧
    (dot w a = θ - b/2 → dot out a < H*θ) := by
  have exactMove : dot out a = H * dot w a + b * (dot z v + dot z e) + dot t a := by
    unfold dot
    simp only [Finset.mul_sum, ← Finset.sum_add_distrib]
    apply Finset.sum_congr rfl
    intro i _
    rw [counts, row]
    ring
  rw [fixed, zero_add] at exactMove
  constructor
  · intro win
    rw [win] at exactMove
    nlinarith [mul_lt_mul_of_pos_left reslow positive]
  · intro loss
    rw [loss] at exactMove
    nlinarith [mul_lt_mul_of_pos_left reshigh positive]

#print axioms derivative
#print axioms traceLimit
#print axioms exponent
#print axioms roundedScore
end ReverseRounding
