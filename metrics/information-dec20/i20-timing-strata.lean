import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace HiddenStratum

/-- Mean squared error decomposition at a given public density q. -/
theorem square (w q a b : ℝ) :
    w*(q-a)^2+(1-w)*(q-b)^2 =
      (q-(w*a+(1-w)*b))^2 + w*(1-w)*(a-b)^2 := by ring

/-- A constant or nearly constant long-class flag can be improved. -/
theorem perturb (eta u : ℝ) (h : u=256*eta) (hp : 0<eta) :
    48*eta^2 < 3*u*eta/2 := by
  rw [h]
  nlinarith [sq_pos_of_pos hp]

/-- Quantitative gain in flag variance from either class.
    Here x,y are the weighted conditional density variances and
    a,b the two gaps between true and false flag probabilities. -/
theorem variance (g x y a b : ℝ)
    (hx : 0 ≤ x) (hy : 0 ≤ y) (hg : g ≤ 1) (hg0 : 0 ≤ g)
    (mass : g^2 ≤ 2^18*(x+y)) (ha : 1/2^16 ≤ a) (hb : y/512 ≤ b) :
    g^6 ≤ 2^89*(x*a^2+y*b^2) := by
  have xsmall : 0 ≤ x*a^2 := mul_nonneg hx (sq_nonneg _)
  have ysmall : 0 ≤ y*b^2 := mul_nonneg hy (sq_nonneg _)
  by_cases h : g^2 ≤ 2^19*x
  · have h2 : 1/2^32 ≤ a^2 := by
      nlinarith [mul_nonneg (sub_nonneg.mpr ha) (show 0 ≤ a+1/2^16 by linarith)]
    have h3 : g^6 ≤ g^2 := by
      have h4 : g^4 ≤ 1 := by simpa using pow_le_pow_left₀ hg0 hg 4
      convert mul_le_mul_of_nonneg_left h4 (sq_nonneg g) using 1 <;> ring
    linarith [mul_le_mul_of_nonneg_left h2 hx]
  · have hy' : g^2 ≤ 2^19*y := by linarith
    have hy3 := pow_le_pow_left₀ (sq_nonneg g) hy' 3
    have hb2 := pow_le_pow_left₀ (show 0 ≤ y/512 by linarith) hb 2
    have hyb := mul_le_mul_of_nonneg_left hb2 hy
    nlinarith only [hy3, hyb, xsmall, ysmall]

/-- Trading the freed reverse information against a no-false-flag lottery. -/
theorem lottery (V F Z R r : ℝ) (hv : 0 ≤ V)
    (hz : Z ≤ 3/4) (hf : 49/64 ≤ F) (hr : 0 ≤ R) (hs : R ≤ r-2*V) :
    (1-V)*R+V ≤ r ∧ (1-V)*F+V*Z ≤ F-V/64 := by
  constructor
  · nlinarith [mul_nonneg hv hr]
  · nlinarith [mul_le_mul_of_nonneg_left hz hv, mul_le_mul_of_nonneg_left hf hv]

theorem threshold (g V K : ℝ) (hg : 1/2^16 ≤ g) (h : g^6 ≤ 2^89*V)
    (hk : 2^175 ≤ K) : g ≤ K*V/64 := by
  have hg0 : 0 ≤ g := by linarith
  have hg5 := pow_le_pow_left₀ (show (0:ℝ) ≤ 1/2^16 by norm_num) hg 5
  have hg6 := mul_le_mul_of_nonneg_left hg5 hg0
  have hv : 0 ≤ V := by linarith [pow_nonneg hg0 6]
  nlinarith only [hg6, h, mul_le_mul_of_nonneg_right hk hv]

#print axioms square
#print axioms perturb
#print axioms variance
#print axioms lottery
#print axioms threshold
end HiddenStratum
