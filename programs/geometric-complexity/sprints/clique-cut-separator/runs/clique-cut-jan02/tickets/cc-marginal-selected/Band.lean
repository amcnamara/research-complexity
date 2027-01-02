import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace EncodingBand

/-- With a zero input bit, a carry can drop but cannot rise. -/
theorem down (x y e d b : ℝ) (hx : 4*b ≤ x) (hy : y = x/2)
    (hd : -b ≤ d) (he : e ≤ b) :
    0 ≤ (x+d) - (y+e) := by linarith

/-- With a one input bit, a carry can rise but cannot drop. -/
theorem up (x y e d b : ℝ) (hx : x ≤ 1-4*b) (hy : y = (1+x)/2)
    (hd : d ≤ b) (he : -b ≤ e) :
    0 ≤ (y+e) - (x+d) := by linarith

/-- Signed difference at one bit. Centering at the fractional residue
    leaves the same linear carry contribution for both input digits. -/
theorem shift (x y n d e : ℝ) (h : y = (n+x)/2) :
    n+(x+d)-2*(y+e) = d-2*e := by linarith

/-- Opposite signs on the free equal pair realize the requested mean sum. -/
theorem realize (p v : ℝ) (hp : 0 < p) (hv : |v| ≤ p) :
    0 ≤ (p+v)/(2*p) ∧ (p+v)/(2*p) ≤ 1 ∧
    (1-p) + p * (2*((p+v)/(2*p))) = 1+v := by
  have h2 : 0 < 2*p := by linarith
  have hh := abs_le.mp hv
  constructor
  · exact div_nonneg (by linarith) h2.le
  constructor
  · exact (div_le_iff₀ h2).mpr (by linarith)
  · rw [← mul_assoc, mul_comm p 2, mul_div_cancel₀ _ h2.ne']
    ring

#print axioms down
#print axioms up
#print axioms shift
#print axioms realize

end EncodingBand
