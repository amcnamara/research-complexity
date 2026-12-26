import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace CountCurve

/-- Squared norm of a translated corner with one exceptional coordinate
and n equal smaller ones, under the three normalization identities. -/
theorem tangent_square {h b n c r α : ℝ}
    (unit : (1+n)*c^2 = 1) (norm : h^2+n*b^2 = r^2)
    (dot : c*h+n*c*b = r*α) (v : ℝ) :
    (h+v*c)^2+n*(b+v*c)^2 = r^2+2*r*α*v+v^2 := by
  linarith only [norm, congrArg (fun z => 2*v*z) dot,
    congrArg (fun z => v^2*z) unit]

/-- The lower slope condition allows clipping the smaller coordinates to
zero. The upper tangent condition is required only before the clipping. -/
theorem clip {h b n c t u : ℝ} (f : ℝ → ℝ)
    (ordered : b ≤ h) (b0 : 0 ≤ b) (c0 : 0 < c)
    (ut : 0 ≤ u) (u1 : u ≤ 1) (t1 : t ≤ 1)
    (nonneg : 0 ≤ f u)
    (growth : ∀ z, u ≤ z → z ≤ 1 → f u + (z-u)*c ≤ f z)
    (tangent : ∀ z, 0 ≤ z → z ≤ 1 → f z ^ 2 ≤ (h+(z-t)*c)^2+n*(b+(z-t)*c)^2) :
    f u ^ 2 ≤ (max (h+(u-t)*c) 0)^2 + n*(max (b+(u-t)*c) 0)^2 := by
  by_cases low : 0 ≤ b+(u-t)*c
  · rw [max_eq_left low, max_eq_left (show 0 ≤ h+(u-t)*c by linarith)]
    exact tangent u ut u1
  replace low := lt_of_not_ge low
  let z := t-b/c
  have z1 : z ≤ 1 := (sub_le_self _ (div_nonneg b0 c0.le)).trans t1
  have zero : b+(z-t)*c = 0 := by
    dsimp [z]
    field_simp
    ring
  have uz : u ≤ z := by
    apply le_of_mul_le_mul_right _ c0
    linarith
  have corner := tangent z (ut.trans uz) z1
  rw [zero] at corner
  have bound : f z ≤ h+(z-t)*c := by
    by_contra! bad
    have pos : 0 ≤ h+(z-t)*c := by linarith
    nlinarith only [corner, mul_pos (sub_pos.mpr bad) (add_pos_of_pos_of_nonneg
      (lt_of_le_of_lt pos bad) pos)]
  have top : f u ≤ h+(u-t)*c := by linarith only [growth z uz z1, bound]
  rw [max_eq_left (nonneg.trans top), max_eq_right low.le]
  nlinarith only [mul_nonneg (sub_nonneg.mpr top) (add_nonneg nonneg (nonneg.trans top))]

#print axioms tangent_square
#print axioms clip

end CountCurve
