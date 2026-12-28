import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

namespace ToleranceLimit

/-- The influences are indexed by distinct inputs, padded with zeros.
    Use the monotone singleton identity and the Fourier energy bound as hypotheses. -/
theorem row (L : ℕ) (f : Fin L → ℚ) (a d : ℚ)
    (hL : 1 ≤ (L : ℚ)) (ha : 0 ≤ a) (ha' : a ≤ 1)
    (var : 1-a ≤ ∑ i, f i)
    (noise : a + (∑ i, f i ^ 2) / 2 ≤ 1-2*d) :
    1 ≤ 4*(L : ℚ)*(1/2-d) := by
  have cs : (∑ i, f i)^2 ≤ (L : ℚ)*(∑ i, f i ^ 2) := by
    simpa using Finset.sum_mul_sq_le_sq_mul_sq Finset.univ (fun _ : Fin L => (1 : ℚ)) f
  have hv : (1-a)^2 ≤ (∑ i, f i)^2 := by
    nlinarith [mul_nonneg (sub_nonneg.mpr ha') (sub_nonneg.mpr var)]
  linarith [mul_le_mul_of_nonneg_left noise (show 0 ≤ (L : ℚ) by positivity),
    mul_nonneg (sub_nonneg.mpr hL) ha, sq_nonneg a]

/-- A simultaneous sum of squared deviations buys a strict gap. -/
theorem gap (J L N Z c S : ℚ)
    (hN : 0 < N) (hL : 0 < L)
    (size : 80*J*L^4 < N) (total : N*S ≤ 5*J*L^2)
    (component : (Z-c)^2 ≤ S) (pad : 1 ≤ 4*L*(1/2-c)) :
    Z < 1/2 := by
  have small : 16*L^2*S < 1 := by
    apply lt_of_mul_lt_mul_left _ hN.le
    linarith [mul_le_mul_of_nonneg_left total (show 0 ≤ 16*L^2 by positivity)]
  have h : (4*L*(Z-c))^2 < 1 := by
    linarith [mul_le_mul_of_nonneg_left component (show 0 ≤ 16*L^2 by positivity)]
  have bound : 4*L*(Z-c) < 1 := by nlinarith
  apply lt_of_mul_lt_mul_left _ hL.le
  linarith

theorem midpoint (N D : ℕ) (h : 2*D ≤ N) : 4*(4*D) ≤ 8*N := by omega

theorem impossible (a b d u : ℚ) (hu : 0 < u)
    (apart : d = 8*u) (triangle : d ≤ a+b) :
    3*u < a ∨ 3*u < b := by
  by_cases h : 3*u < a
  · exact Or.inl h
  · exact Or.inr (by linarith)

#print axioms row
#print axioms gap
#print axioms midpoint
#print axioms impossible
end ToleranceLimit
