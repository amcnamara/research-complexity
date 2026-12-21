import Mathlib.MeasureTheory.Measure.Haar.NormedSpace

namespace SpectralResidual

theorem gaussian (z t : ℝ) :
    t^2/2 - (z-t)^2/2 = z*t-z^2/2 := by ring

theorem polar (a b s : ℝ) (ha : |a| ≤ s) (hb : |b| ≤ s) :
    |a-b| ≤ 2*s := by
  linarith [abs_sub a b]

theorem marked (a b c x y z : ℝ) :
    a*b*c*x*y*z - (1+a*x)*(1+b*y)*(1+c*z) =
    -1 - a*x - b*y - c*z - a*b*x*y - a*c*x*z - b*c*y*z := by ring

noncomputable def entropy (x : ℝ) : ℝ :=
  -x*Real.log x - (1-x)*Real.log (1-x)

theorem rare (p q : ℝ) (hp : 0 < p) (hp' : p < 1)
    (hq : 0 < q) (hq' : q ≤ 1) :
    entropy (p*q) - q*entropy p ≤ p*q*(1-Real.log q) := by
  have h : 0 < 1-p*q := by nlinarith
  have h1 := Real.log_le_sub_one_of_pos (inv_pos.mpr h)
  rw [Real.log_inv] at h1
  have h2 := mul_le_mul_of_nonneg_left h1 h.le
  have h3 := Real.log_nonpos (show 0 ≤ 1-p by linarith)
    (show 1-p ≤ 1 by linarith)
  have h4 := mul_nonpos_of_nonneg_of_nonpos
    (show 0 ≤ q*(1-p) by nlinarith) h3
  unfold entropy
  rw [Real.log_mul hp.ne' hq.ne']
  rw [mul_sub, mul_inv_cancel₀ h.ne'] at h2
  linarith

#print axioms gaussian
#print axioms polar
#print axioms marked
#print axioms rare
end SpectralResidual
