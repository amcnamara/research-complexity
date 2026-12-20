import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Algebra.Order.Ring.Basic
import Mathlib.Algebra.Order.Field.Basic

namespace CountEnvelope

/-- For a tail count u ≥ R ≥ 2, the one common quadratic component
dominates the desired weight. The top power is 2+e. -/
theorem tail (u R : ℝ) (e : ℕ) (hu : R ≤ u) (hr : 2 ≤ R) :
    R^(e+2)-R^2+u^2 ≤ u^(e+2) := by
  have h0 : 0 ≤ R := by linarith
  have h1 : 1 ≤ R^e := one_le_pow₀ (by linarith)
  have h2 : R^e ≤ u^e := pow_le_pow_left₀ h0 hu e
  have h3 : R^2 ≤ u^2 := pow_le_pow_left₀ h0 hu 2
  rw [pow_add, pow_add]
  nlinarith only [mul_nonneg (sub_nonneg.mpr h2) (sq_nonneg u),
    mul_nonneg (sub_nonneg.mpr h1) (sub_nonneg.mpr h3)]

/-- After dividing partition functions by the central multiplicity.
z is the true partition, center is the total of the retained weights
with correct multiplicities and leakage measures the off-center excess. -/
theorem normalization (z center leakage tails q v : ℝ) (hz : 1 ≤ z)
    (hc : center ≤ z) (hl : leakage ≤ 6*q) (ht : tails ≤ 3*q)
    (hq : 0 ≤ q) (hv : v = center + leakage + tails) :
    v/z ≤ 1 + 9*q := by
  rw [div_le_iff₀ (by linarith : 0 < z)]
  nlinarith

/-- A bounded remainder in each of two opposite interior directions
controls the odd leading form from the global height bound. -/
theorem opposite (a t s plus minus budget error : ℝ)
    (hp : a*t + plus ≤ budget)
    (hm : -a*t + minus ≤ budget)
    (h1 : -error ≤ plus)
    (h2 : -error ≤ minus)
    (ht : 0 ≤ t)
    (hs : budget + error ≤ s) :
    |a| * t ≤ s := by
  rw [← abs_of_nonneg ht, ← abs_mul]
  exact abs_le.mpr ⟨by linarith, by linarith⟩

#print axioms tail
#print axioms normalization
#print axioms opposite
end CountEnvelope
