import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace LocalFit
open Finset

/-- In the interior an absolute conditional error controls the odds ratio. -/
theorem odds_error (p q δ ε : ℝ) (hd : 0 < δ) (hp : δ ≤ p)
    (hpc : δ ≤ 1-p) (he : 0 ≤ ε) (he' : ε ≤ δ/2)
    (h : |q-p| ≤ ε) :
    |(q*(1-p))/(p*(1-q))-1| ≤ 2*ε/δ^2 := by
  have hp' : 0 < p := by linarith
  have hq : δ/2 ≤ 1-q := by linarith [(abs_le.mp h).2]
  have hq' : 0 < 1-q := by linarith
  have hden : δ^2 ≤ 2*(p*(1-q)) := by
    nlinarith [mul_le_mul hp hq (by linarith : 0 ≤ δ/2) hp'.le]
  have hpos : 0 < p*(1-q) := mul_pos hp' hq'
  rw [div_sub_one hpos.ne', show q*(1-p)-p*(1-q) = q-p by ring, abs_div, abs_of_pos hpos]
  apply (div_le_div_iff₀ hpos (pow_pos hd 2)).mpr
  calc
    _ ≤ ε * δ^2 := mul_le_mul_of_nonneg_right h (sq_nonneg _)
    _ ≤ ε * (2*(p*(1-q))) := mul_le_mul_of_nonneg_left hden he
    _ = _ := by ring

/-- Transfer at a first bad edge over a finite injection of allowed starts. -/
theorem transfer {ι : Type} [DecidableEq ι] (s t : Finset ι)
    (p : ι → ℝ) (hp : ∀ i, 0 ≤ p i) (w : ℝ) (hw : 0 ≤ w)
    (f : ι → ι) (hi : Set.InjOn f s) (ht : ∀ i ∈ s, f i ∈ t)
    (h : ∀ i ∈ s, p i ≤ w * p (f i)) :
    ∑ i ∈ s, p i ≤ w * ∑ j ∈ t, p j := by
  calc
    _ ≤ ∑ i ∈ s, w * p (f i) := sum_le_sum h
    _ = w * ∑ j ∈ s.image f, p j := by rw [sum_image hi, mul_sum]
    _ ≤ _ := by
      apply mul_le_mul_of_nonneg_left _ hw
      apply sum_le_sum_of_subset_of_nonneg
      · intro j hj
        obtain ⟨i, hm, rfl⟩ := mem_image.mp hj
        exact ht i hm
      · exact fun j _ _ => hp j

#print axioms odds_error
#print axioms transfer
end LocalFit
