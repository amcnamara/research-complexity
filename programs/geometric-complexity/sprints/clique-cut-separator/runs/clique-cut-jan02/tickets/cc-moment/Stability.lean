import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Algebra.BigOperators.Ring.Finset

/-! Finite inequalities used in the proof of stability under repeated cuts.
The interpolation, tensor compression and Boolean realization remain separate. -/

namespace MomentStability
open Finset

/-- Transfer an interpolation leverage bound into domination by a signed form.
    u is its positive part and z is the magnitude of its negative part. -/
theorem variation (u z ε : ℝ) (hu : 0 ≤ u) (he : 0 ≤ ε) (hs : ε ≤ 1 / 2)
    (hz : z ≤ ε * u) :
    0 ≤ u - z ∧ u + z ≤ (1 + 4 * ε) * (u - z) := by
  have h : 2*z ≤ u := by linarith [mul_le_mul_of_nonneg_right hs hu]
  constructor
  · linarith
  · linarith [mul_le_mul_of_nonneg_left h he]

/-- The finite difference that isolates the linear contribution from deterministic
    replacements, even when the pair terms have either sign. -/
theorem thinning (c a b M : ℝ) (h₀ : |c| ≤ M)
    (h₁ : |c + a + b| ≤ M) (hh : |c + a/2 + b/4| ≤ M) :
    |a| ≤ 8*M := by
  rw [abs_le] at h₀ h₁ hh ⊢
  constructor <;> linarith

/-- Squared Frobenius energy left outside the largest rows or columns. -/
theorem tail {ι : Type*} (s : Finset ι) (a : ι → ℝ) (h K : ℝ)
    (hk : 0 ≤ K) (hn : ∀ i ∈ s, 0 ≤ a i)
    (hb : ∀ i ∈ s, h * a i ≤ K) (hs : ∑ i ∈ s, a i ≤ K) :
    h * ∑ i ∈ s, (a i)^2 ≤ K^2 := by
  rw [mul_sum, sq K]
  calc
    _ ≤ ∑ i ∈ s, K * a i := by
      apply sum_le_sum
      intro i hi
      rw [sq, ← mul_assoc]
      exact mul_le_mul_of_nonneg_right (hb i hi) (hn i hi)
    _ ≤ _ := by rw [← mul_sum]; exact mul_le_mul_of_nonneg_left hs hk

/-- The linear term readout bound, using the signed covariance estimate. -/
theorem contraction {ι : Type*} (s : Finset ι) (v a : ι → ℝ) (m C K : ℝ)
    (hc : 0 ≤ C) (hv : ∀ i ∈ s, m * v i ≤ C * (a i)^2)
    (ha : ∑ i ∈ s, (a i)^2 ≤ K) :
    m * ∑ i ∈ s, v i ≤ C*K := by
  rw [mul_sum]
  calc
    _ ≤ ∑ i ∈ s, C * (a i)^2 := sum_le_sum hv
    _ ≤ _ := by rw [← mul_sum]; exact mul_le_mul_of_nonneg_left ha hc

/-- Apply the centered interval inequality to a localized test.
    v is the new reading of q times the square, n the square norm,
    l and u the endpoints, ε the proven relative distortion. -/
theorem recenter (v n l u ε : ℝ) (hn : 0 ≤ n) (he : 0 ≤ ε)
    (hl : 0 ≤ l) (hmargin : ε*u ≤ l)
    (hc : |v - (l+u)/2*n| ≤ (1+ε)*((u-l)/2)*n) :
    l*n/2 ≤ v := by
  have ha := (abs_le.mp hc).1
  have hε : ε * (u - l) ≤ l := by linarith [mul_nonneg he hl]
  linarith [mul_le_mul_of_nonneg_right hε hn]

/-- The negative interval for the main loss before adding the auxiliary masks. -/
theorem negative (v n η ε : ℝ) (hn : 0 ≤ n) (hη : 0 ≤ η) (he : ε ≤ 1/5)
    (hc : |v + (5*η/4)*n| ≤ (1+ε)*(3*η/4)*n) :
    v ≤ -(η/3)*n := by
  have ha := (abs_le.mp hc).2
  linarith [mul_nonneg hη hn, mul_le_mul_of_nonneg_right he (mul_nonneg hη hn)]

/-- Distance tradeoff in the marked-layer rectangle estimate. -/
theorem distances (x y z : ℝ) (hz : 0 ≤ z) (h : z ≤ x+y) :
    z^2 ≤ 2*(x^2+y^2) := by
  nlinarith [sq_nonneg (x-y), mul_nonneg (sub_nonneg.mpr h) (show 0 ≤ x+y+z by linarith)]

#print axioms variation
#print axioms thinning
#print axioms tail
#print axioms contraction
#print axioms recenter
#print axioms negative
#print axioms distances
end MomentStability
