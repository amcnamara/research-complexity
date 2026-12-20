import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Analysis.Calculus.Deriv.Shift
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Control the length of each large third-derivative component by finite differences. -/
namespace GrowthReview
open Set

noncomputable def step (s : ℝ) (f : ℝ → ℝ) (x : ℝ) := f (x+s) - f x

theorem shifted {f g : ℝ → ℝ} (hf : ∀ x, HasDerivAt f (g x) x) (s x : ℝ) :
    HasDerivAt (step s f) (step s g x) x :=
  ((hf (x+s)).comp_add_const x s).sub (hf x)

theorem first {f g : ℝ → ℝ} (hf : ∀ x, HasDerivAt f (g x) x) (x s : ℝ) (hs : 0 < s) :
    ∃ y ∈ Ioo x (x+s), step s f x = g y * s := by
  have hc : Continuous f := continuous_iff_continuousAt.mpr (fun z => (hf z).continuousAt)
  obtain ⟨y, hy, eq⟩ := exists_hasDerivAt_eq_slope f g (lt_add_of_pos_right x hs)
    hc.continuousOn (fun z _ => hf z)
  rw [add_sub_cancel_left, eq_div_iff hs.ne'] at eq
  exact ⟨y, hy, eq.symm⟩

theorem third {f g j k : ℝ → ℝ} (hf : ∀ x, HasDerivAt f (g x) x)
    (hg : ∀ x, HasDerivAt g (j x) x) (hj : ∀ x, HasDerivAt j (k x) x)
    (x s : ℝ) (hs : 0 < s) :
    ∃ w ∈ Ioo x (x+3*s), step s (step s (step s f)) x = k w * s^3 := by
  obtain ⟨y, hy, e⟩ := first (shifted (shifted hf s) s) x s hs
  obtain ⟨z, hz, d⟩ := first (shifted hg s) y s hs
  obtain ⟨w, hw, c⟩ := first hj z s hs
  refine ⟨w, ⟨by linarith only [hy.1,hz.1,hw.1], by linarith only [hy.2,hz.2,hw.2]⟩, ?_⟩
  rw [e,d,c]
  ring

theorem span {f g j k : ℝ → ℝ} (hf : ∀ x, HasDerivAt f (g x) x)
    (hg : ∀ x, HasDerivAt g (j x) x) (hj : ∀ x, HasDerivAt j (k x) x)
    (x s B M : ℝ) (hs : 0 < s)
    (high : ∀ w ∈ Ioo x (x+3*s), B ≤ |k w|)
    (bounded : ∀ w ∈ Icc x (x+3*s), |f w| ≤ M) :
    B * s^3 ≤ 8 * M := by
  obtain ⟨w,hw,e⟩ := third hf hg hj x s hs
  have a := abs_le.mp (bounded x ⟨le_rfl, by linarith⟩)
  have b := abs_le.mp (bounded (x+s) ⟨by linarith, by linarith⟩)
  have c := abs_le.mp (bounded (x+s+s) ⟨by linarith, by linarith⟩)
  have d := abs_le.mp (bounded (x+s+s+s) ⟨by linarith, by linarith⟩)
  apply le_trans (mul_le_mul_of_nonneg_right (high w hw) (pow_nonneg hs.le 3))
  rw [← abs_of_nonneg (pow_nonneg hs.le 3), ← abs_mul, ← e]
  unfold step
  exact abs_le.mpr ⟨by linarith, by linarith⟩

#print axioms GrowthReview.third
#print axioms GrowthReview.span
end GrowthReview
