import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Analysis.SpecialFunctions.Log.Deriv
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith

namespace PrivateEntropy
open Set

private theorem minOne (f d : ℝ → ℝ) (hd : ∀ x, 0 < x → HasDerivAt f (d x) x)
    (left : ∀ x, 0 < x → x ≤ 1 → d x ≤ 0)
    (right : ∀ x, 1 ≤ x → 0 ≤ d x)
    (x : ℝ) (hx : 0 < x) : f 1 ≤ f x := by
  rcases le_total x 1 with h | h
  · have hm : AntitoneOn f (Icc x 1) := by
      apply antitoneOn_of_hasDerivWithinAt_nonpos (f' := d) (convex_Icc x 1)
      · exact fun y hy => (hd y (hx.trans_le hy.1)).continuousAt.continuousWithinAt
      · exact fun y hy => (hd y (hx.trans_le (mem_Icc.mp (interior_subset hy)).1)).hasDerivWithinAt
      · intro y hy
        obtain ⟨ha,hb⟩ := mem_Icc.mp (interior_subset hy)
        exact left y (hx.trans_le ha) hb
    exact hm (left_mem_Icc.mpr h) (right_mem_Icc.mpr h) h
  · have hm : MonotoneOn f (Icc 1 x) := by
      apply monotoneOn_of_hasDerivWithinAt_nonneg (f' := d) (convex_Icc 1 x)
      · exact fun y hy => (hd y (zero_lt_one.trans_le hy.1)).continuousAt.continuousWithinAt
      · exact fun y hy => (hd y (zero_lt_one.trans_le
          (mem_Icc.mp (interior_subset hy)).1)).hasDerivWithinAt
      · exact fun y hy => right y (mem_Icc.mp (interior_subset hy)).1
    exact hm (left_mem_Icc.mpr h) (right_mem_Icc.mpr h) h

noncomputable def err (x : ℝ) := x * Real.log x - (x-1) - (x-1)^2/2 + (x-1)^3/6
noncomputable def slope (x : ℝ) := Real.log x - (x-1) + (x-1)^2/2
noncomputable def gap (x : ℝ) := (x-1) - (x-1)^2/2 + (x-1)^3/3 - Real.log x

private theorem errDeriv (x : ℝ) (hx : 0 < x) : HasDerivAt err (slope x) x := by
  have hi := hasDerivAt_id' x
  have h := hi.sub_const 1
  unfold err slope
  convert ((((hi.mul (Real.hasDerivAt_log hx.ne')).sub h).sub
    ((h.pow 2).div_const 2)).add ((h.pow 3).div_const 6)) using 1
  field_simp
  ring

private theorem gapDeriv (x : ℝ) (hx : 0 < x) :
    HasDerivAt gap ((x-1)^3 / x) x := by
  have h := (hasDerivAt_id' x).sub_const 1
  unfold gap
  convert (((h.sub ((h.pow 2).div_const 2)).add
    ((h.pow 3).div_const 3)).sub (Real.hasDerivAt_log hx.ne')) using 1
  field_simp
  ring

private theorem slopeMono : MonotoneOn slope (Ioi 0) := by
  have hd : ∀ x : ℝ, 0 < x → HasDerivAt slope ((x-1)^2 / x) x := by
    intro x hx
    have h := (hasDerivAt_id' x).sub_const 1
    unfold slope
    convert (((Real.hasDerivAt_log hx.ne').sub h).add ((h.pow 2).div_const 2)) using 1
    field_simp
    ring
  apply monotoneOn_of_hasDerivWithinAt_nonneg (f' := fun x => (x-1)^2 / x) (convex_Ioi 0)
  · exact fun y hy => (hd y hy).continuousAt.continuousWithinAt
  · exact fun y hy => (hd y (interior_subset hy)).hasDerivWithinAt
  · exact fun y hy => div_nonneg (sq_nonneg _) (le_of_lt (mem_Ioi.mp (interior_subset hy)))

/-- Uniform cubic remainder for the rescaled entropy, including zero. -/
theorem cubic (x : ℝ) (hx : 0 ≤ x) : 0 ≤ err x ∧ err x ≤ (x-1)^4/3 := by
  rcases hx.eq_or_lt with h | h
  · subst x
    norm_num [err]
  have hs : slope 1 = 0 := by norm_num [slope]
  have hl := minOne err slope errDeriv
    (fun y hy hy1 => hs ▸ slopeMono hy (show 1 ∈ Ioi (0:ℝ) from mem_Ioi.mpr zero_lt_one) hy1)
    (fun y hy => hs ▸ slopeMono (show 1 ∈ Ioi (0:ℝ) from mem_Ioi.mpr zero_lt_one)
      (show y ∈ Ioi (0:ℝ) from mem_Ioi.mpr (zero_lt_one.trans_le hy)) hy) x h
  have hg := minOne gap (fun y => (y-1)^3 / y) gapDeriv
    (fun y hy hy1 => div_nonpos_of_nonpos_of_nonneg (by
      rw [show (y-1)^3 = (y-1)^2*(y-1) by ring]
      exact mul_nonpos_of_nonneg_of_nonpos (sq_nonneg _) (sub_nonpos.mpr hy1)) hy.le)
    (fun y hy => div_nonneg (pow_nonneg (sub_nonneg.mpr hy) _) (zero_le_one.trans hy)) x h
  have he : err 1 = 0 := by norm_num [err]
  have hh : gap 1 = 0 := by norm_num [gap]
  rw [he] at hl
  rw [hh] at hg
  refine ⟨hl, ?_⟩
  have hp := mul_nonneg hx hg
  unfold err gap at *
  linarith

#print axioms cubic
end PrivateEntropy
