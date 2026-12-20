import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace RevealReserve

/-- Interior reference. The two information bounds are expressed in nats. -/
theorem reference (u d τ v a w D E : ℝ) (hl : d ≤ u)
    (hu : u ≤ 1-d) (ht : 0 ≤ τ) (htw : τ ≤ w)
    (ha : 2*a ≤ d*(1-d)*τ^2) (he : 0 ≤ E)
    (upper : E*u*(1-u) ≤ (v-u)^2) (lower : (v-u)^2*w^2 ≤ D) :
    2*a*E ≤ D := by
  have hdu : d*(1-d) ≤ u*(1-u) := by
    nlinarith only [mul_nonneg (sub_nonneg.mpr hl) (sub_nonneg.mpr (show u ≤ 1-d from hu))]
  have ht2 : τ^2 ≤ w^2 := by
    nlinarith only [mul_nonneg (sub_nonneg.mpr htw) (show 0 ≤ w + τ by linarith)]
  calc
    _ ≤ (d*(1-d)*τ^2)*E := mul_le_mul_of_nonneg_right ha he
    _ ≤ (u*(1-u)*τ^2)*E :=
      mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right hdu (sq_nonneg _)) he
    _ = E*u*(1-u)*τ^2 := by ring
    _ ≤ (v-u)^2*τ^2 := mul_le_mul_of_nonneg_right upper (sq_nonneg _)
    _ ≤ (v-u)^2*w^2 := mul_le_mul_of_nonneg_left ht2 (sq_nonneg _)
    _ ≤ D := lower

/-- The erasure gain is recovered after subtracting conditional entropy. -/
theorem thinning (a c h0 h1 h2 h3 : ℝ)
    (hc : (1-a)*c=a)
    (h : h2 = (1-a)*(h0+c*h1)) :
    h2 - (1-a)*(h0+c*h3) = a*(h1-h3) := by
  rw [h]
  nlinarith only [congrArg (fun t => t*(h1-h3)) hc]

/-- Force a saving to pay for divergence on the revealed requests. -/
theorem square (k l x a b : ℝ) (hl : l^2 ≤ k*b) (hk : 0 < k) :
    4*a*(x*l-a*b) ≤ k*x^2 := by
  apply le_of_mul_le_mul_left _ hk
  nlinarith only [sq_nonneg (k*x-2*a*l), mul_le_mul_of_nonneg_left hl (sq_nonneg a)]

/-- Subtract the information used in an independent trial before retention. -/
theorem split (a β f c δ r j v : ℝ) (hb : 0 < β)
    (hj : j ≤ β*r) (hv : a^2*β*c*δ ≤ v) (rest : β*f ≤ j-v) :
    f+a^2*c*δ ≤ r := by
  apply le_of_mul_le_mul_left _ hb
  nlinarith only [hj,hv,rest]

#print axioms reference
#print axioms thinning
#print axioms square
#print axioms split
end RevealReserve
