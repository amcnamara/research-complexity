import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace DepthReview

/-- Conditional entropy tilt: if u is the root divergence per chosen
site, take parameter u/2 in the directional exponential bound. -/
theorem tilt (u b d : ℝ) (hu : 0 < u)
    (h : (u/2)*d ≤ u^2 + b*(u/2)^2) :
    d ≤ (2+b/2)*u := by
  apply le_of_mul_le_mul_left _ hu
  linarith only [h]

/-- The fixed message charge and selected charge combine with
one allowance for each density replacement. -/
theorem wire (a g M D S E F I R C K L : ℝ)
    (ha : a ≤ g) (hg : g ≤ 1) (hp : 0 ≤ g)
    (hk : 0 ≤ K)
    (full : F ≤ M + a^2) (allTilt : D ≤ F + K*a)
    (sampling : S ≤ D + L*g) (selectedTilt : E ≤ S + K*g)
    (information : I ≤ E + g^2) (repair : R ≤ I + C*g)
    (ha0 : 0 ≤ a) : R ≤ M + (C+L+2*K+2)*g := by
  have h₁ := mul_nonneg (sub_nonneg.mpr hg) hp
  have h₂ := mul_nonneg (show 0 ≤ 1-a by linarith) ha0
  linarith only [ha,h₁,h₂,full,allTilt,sampling,selectedTilt,information,repair,
    mul_le_mul_of_nonneg_left ha hk]

/-- Correcting an estimate by an input-independent mixing weight.
u is the target mass, v the actual mass. -/
theorem mix (u v rho e floor : ℝ) (h : u ≤ v)
    (he : v-u ≤ e) (hp : 0 ≤ rho) (hmin : floor ≤ u)
    (hbudget : e ≤ rho*floor) : 0 ≤ u - (1-rho)*v := by
  linarith only [he, hbudget, mul_le_mul_of_nonneg_left (hmin.trans h) hp]

#print axioms tilt
#print axioms wire
#print axioms mix
end DepthReview
