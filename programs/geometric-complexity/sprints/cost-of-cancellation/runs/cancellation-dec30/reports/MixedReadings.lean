import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MixedReadings
open Finset

/-- Recombine two consecutive restricted second moment estimates.
The sums use weights on the full cubes, not conditional weights. -/
theorem rectangle {Y A : Type*} (s : Finset Y) (a : Finset A)
    (u : Y → ℝ) (v : Y → A → ℝ) (w : A → ℝ)
    (ca cb : ℝ) (hc : 0 ≤ ca)
    (left : ∀ y ∈ s, u y ≤ ca * ∑ i ∈ a, v y i)
    (right : ∀ i ∈ a, ∑ y ∈ s, v y i ≤ cb * w i) :
    ∑ y ∈ s, u y ≤ ca * cb * ∑ i ∈ a, w i := by
  calc
    _ ≤ ∑ y ∈ s, ca * ∑ i ∈ a, v y i := sum_le_sum left
    _ = ca * ∑ i ∈ a, ∑ y ∈ s, v y i := by rw [← mul_sum, sum_comm]
    _ ≤ ca * ∑ i ∈ a, cb * w i :=
      mul_le_mul_of_nonneg_left (sum_le_sum right) hc
    _ = _ := by rw [← mul_sum, mul_assoc]

/-- The tensor covariance constant from two scalar bounds, once the
half-sum of those scalar bounds is bounded by concavity. -/
theorem covariance (ca cb t : ℝ) (h0 : 0 ≤ ca + cb) (h : ca + cb ≤ 2*t) :
    ca*cb ≤ t^2 := by
  have hs := mul_self_le_mul_self h0 h
  nlinarith [sq_nonneg (ca-cb)]

/-- Discarding large supports costs at most one direction per slot. -/
theorem discard {I : Type*} (s : Finset I) (w : I → ℝ)
    (t d : ℝ) (ht : 0 < t) (hw : ∀ i ∈ s, t ≤ w i)
    (htotal : ∑ i ∈ s, w i ≤ d*t/8) : (s.card : ℝ) ≤ d/8 := by
  have h := (sum_le_sum hw).trans htotal
  rw [sum_const, nsmul_eq_mul] at h
  apply le_of_mul_le_mul_right _ ht
  linarith

/-- Bound the absolute trace against an orthogonal projection by
adding the individual bounds for the remaining small rectangles. -/
theorem projected {I : Type*} (s : Finset I) (a z : I → ℝ)
    (d g c : ℝ) (hc : 0 ≤ c) (hd : 0 ≤ d)
    (each : ∀ i ∈ s, |z i| ≤ c * a i)
    (var : ∑ i ∈ s, a i ≤ g*d) (scale : c*g ≤ 1/64) :
    ∑ i ∈ s, z i ≤ d/64 := by
  calc
    _ ≤ ∑ i ∈ s, c * a i :=
      sum_le_sum fun i hi => (le_abs_self _).trans (each i hi)
    _ = c * ∑ i ∈ s, a i := by rw [mul_sum]
    _ ≤ c * (g*d) := mul_le_mul_of_nonneg_left var hc
    _ ≤ d/64 := by rw [← mul_assoc]; linarith [mul_le_mul_of_nonneg_right scale hd]

/-- A weak spectral subspace, after removal of the large directions,
cannot have dimension exceeding one eighth of the ambient dimension. -/
theorem spectral (d lost bad inside frequent small : ℝ)
    (hl : lost ≤ d/8) (hdim : bad - lost ≤ inside)
    (weak : frequent ≤ inside/8)
    (traceId : frequent + small = inside/4)
    (bound : small ≤ d/64) : bad ≤ d/4 := by
  linarith

/-- For the block indicators the product of the feature norm and
the vector norm, summed across all terms, meets the trace lower bound. -/
theorem blocks (q k z : ℝ) (hz : z ≠ 0) :
    (q^2*z^2)*((1/z)*(k/4))*(k/z) = (q*k)^2/4 := by
  rw [show (1:ℝ)/z = z⁻¹ from one_div z, div_eq_mul_inv k z]
  calc
    _ = (q*k)^2/4 * (z*z⁻¹)^2 := by ring
    _ = _ := by rw [mul_inv_cancel₀ hz]; ring

end MixedReadings
