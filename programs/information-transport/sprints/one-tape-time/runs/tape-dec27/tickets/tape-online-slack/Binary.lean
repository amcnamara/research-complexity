import Mathlib.Analysis.SpecialFunctions.Log.NegMulLog
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Equation (11) in joint.md, in natural logarithms. The two laws are
    supported on a binary alphabet. Conditional laws give no weight to
    outcomes absent under the prior. -/

namespace TapeSlack
open Real Set

noncomputable def deficit (x : ℝ) : ℝ := log 2 + x*log x + (1-x)*log (1-x)

noncomputable def divergence (u v : ℝ) : ℝ :=
  u*(log u - log v) + (1-u)*(log (1-u) - log (1-v))

private noncomputable def gap (x : ℝ) : ℝ :=
  x*log x + (1-x)*log (1-x) - (2*x-1)^2 / 2

private theorem convex_gap : ConvexOn ℝ (Icc (0:ℝ) 1) gap := by
  refine convexOn_of_hasDerivWithinAt2_nonneg (convex_Icc _ _)
    (f' := fun x ↦ log x - log (1-x) - 2*(2*x-1))
    (f'' := fun x ↦ 1/x + 1/(1-x) - 4) ?_ ?_ ?_ ?_
  · unfold gap
    exact ((continuous_mul_log.add (continuous_mul_log.comp
      (continuous_const.sub continuous_id'))).sub (by fun_prop)).continuousOn
  · rw [interior_Icc]
    intro x hx
    have dx := hasDerivAt_id' x
    have dy := dx.const_sub 1
    have t := (((dx.const_mul 2).sub_const 1).pow 2).div_const 2
    have m := (hasDerivAt_mul_log hx.1.ne').add
      ((hasDerivAt_mul_log (sub_pos.mpr hx.2).ne').comp x dy)
    apply HasDerivAt.hasDerivWithinAt
    convert m.sub t using 1
    ring
  · rw [interior_Icc]
    intro x hx
    have dx := hasDerivAt_id' x
    have dy := dx.const_sub 1
    have t := (((dx.const_mul 2).sub_const 1).const_mul 2)
    have m := (hasDerivAt_log hx.1.ne').sub (dy.log (sub_pos.mpr hx.2).ne')
    apply HasDerivAt.hasDerivWithinAt
    convert m.sub t using 1
    ring
  · rw [interior_Icc]
    intro x hx
    have h := hx.1
    have k := sub_pos.mpr hx.2
    change 0 ≤ 1/x + 1/(1-x) - 4
    field_simp
    apply div_nonneg _ (mul_nonneg h.le k.le)
    nlinarith [sq_nonneg (2*x-1)]

private theorem half_square {v : ℝ} (hv : v ∈ Icc (0:ℝ) 1) :
    (2*v-1)^2 ≤ 2 * deficit v := by
  have hw : 1-v ∈ Icc (0:ℝ) 1 := ⟨sub_nonneg.mpr hv.2, sub_le_self 1 hv.1⟩
  have h := convex_gap.2 hv hw (by norm_num : (0:ℝ) ≤ 1/2)
    (by norm_num : (0:ℝ) ≤ 1/2) (by norm_num)
  simp only [smul_eq_mul] at h
  rw [show (1:ℝ)/2*v + 1/2*(1-v) = 1/2 by ring] at h
  unfold gap at h
  rw [show (1:ℝ)-1/2 = 1/2 by norm_num, sub_sub_cancel,
    log_div (by norm_num) (by norm_num), log_one] at h
  unfold deficit
  linarith

private theorem mass {x y : ℝ} (hx : 0 ≤ x) (hy : 0 ≤ y) (support : y = 0 → x = 0) :
    x * (log 2 + 2*log y - log x) ≤ 2*y^2 - x := by
  rcases hx.eq_or_lt with h|h
  · rw [← h]
    simp
    positivity
  have pos : 0 < y := hy.lt_of_ne (fun e ↦ h.ne (support e.symm).symm)
  have j := log_le_sub_one_of_pos (by positivity : 0 < (2*y^2)/x)
  rw [log_div (by positivity) h.ne', log_mul (by norm_num) (by positivity),
    log_pow, Nat.cast_ofNat] at j
  calc
    _ ≤ x * (2*y^2/x - 1) := mul_le_mul_of_nonneg_left j hx
    _ = _ := by field_simp

theorem binary_change {u v : ℝ} (hu : u ∈ Icc (0:ℝ) 1) (hv : v ∈ Icc (0:ℝ) 1)
    (z : v = 0 → u = 0) (o : v = 1 → u = 1) :
    deficit u ≤ 2 * divergence u v + 2 * deficit v := by
  have left := mass hu.1 hv.1 z
  have right := mass (sub_nonneg.mpr hu.2) (sub_nonneg.mpr hv.2)
    (fun h ↦ sub_eq_zero.mpr (o (sub_eq_zero.mp h).symm).symm)
  have h := half_square hv
  unfold deficit divergence at *
  linarith

#print axioms binary_change
end TapeSlack
