import Mathlib.Analysis.SpecialFunctions.Log.Deriv
import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PairSeed

open Real Set

theorem logRatio {a b : ℝ} (ha : 0 < a) (hab : a ≤ b) :
    2*(b-a)/(b+a) ≤ log b - log a := by
  let f (x : ℝ) := log x - 2*(x-a)/(x+a)
  have hd (x : ℝ) (hx : x ∈ Ici a) :
      HasDerivAt f (x⁻¹ - (2*(x+a)-2*(x-a))/(x+a)^2) x := by
    have hp : 0 < x := ha.trans_le hx
    have hp' : x+a ≠ 0 := (add_pos hp ha).ne'
    convert (Real.hasDerivAt_log hp.ne').sub
      ((((hasDerivAt_id' x).sub_const a).const_mul 2).div
        ((hasDerivAt_id' x).add_const a) hp') using 1
    ring
  have hm : MonotoneOn f (Ici a) := by
    apply monotoneOn_of_deriv_nonneg (convex_Ici a)
    · exact fun x hx => (hd x hx).continuousAt.continuousWithinAt
    · exact fun x hx => (hd x (interior_subset hx)).differentiableAt.differentiableWithinAt
    intro x hx
    have hx' : x ∈ Ici a := interior_subset hx
    have hp : 0 < x := ha.trans_le hx'
    have hp' : 0 < x+a := add_pos hp ha
    rw [(hd x hx').deriv]
    field_simp
    apply div_nonneg _ (mul_nonneg hp.le (sq_nonneg _))
    nlinarith [sq_nonneg (x-a)]
  have h := hm (left_mem_Ici) (mem_Ici.mpr hab) hab
  simp [f] at h
  linarith

/-- Compare the logarithms of the two derivative magnitudes, using
the bounds on the slope sum, difference and integral. -/
theorem compare {a b dx df : ℝ} (ha : 0 < a) (hx : 0 ≤ dx)
    (hs : a+b ≤ 16/5) (hd : 16/3*dx ≤ b-a) (hi : df ≤ 8/5*dx) :
    2*df ≤ log b - log a := by
  have hab : a ≤ b := by linarith
  refine le_trans ?_ (logRatio ha hab)
  apply (le_div_iff₀ (show 0 < b+a by linarith)).mpr
  nlinarith [mul_le_mul_of_nonneg_right hi (show 0 ≤ b+a by linarith),
    mul_le_mul_of_nonneg_left hs hx]

/-- Matching the first and second moments gives the product error law. -/
theorem twoWrong (w θ δ : ℝ) :
    w^2+θ*(-2*w*δ+θ*δ^2) = (w-θ*δ)^2 := by ring

#print axioms logRatio
#print axioms compare
#print axioms twoWrong
end PairSeed
