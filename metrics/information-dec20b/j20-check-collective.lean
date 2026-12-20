import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.Linarith

namespace SliceReview
open Finset

/-- On a central level the target is bounded pointwise by w times
the product reference. The rival remains on the whole sample space. -/
theorem restrictAffinity {Ω : Type*} (s t : Finset Ω) (sub : s ⊆ t)
    (p q r : Ω → ℝ) (w : ℝ) (hw : 0 ≤ w)
    (dom : ∀ x ∈ s, p x ≤ w * q x)
    (hr : ∀ x ∈ s, 0 ≤ r x) :
    ∑ x ∈ s, Real.sqrt (p x * r x) ≤
      Real.sqrt w * ∑ x ∈ t, Real.sqrt (q x * r x) := by
  calc
    _ ≤ ∑ x ∈ s, Real.sqrt (w * (q x * r x)) := by
      apply sum_le_sum
      intro x hx
      apply Real.sqrt_le_sqrt
      rw [← mul_assoc]
      exact mul_le_mul_of_nonneg_right (dom x hx) (hr x hx)
    _ ≤ ∑ x ∈ t, Real.sqrt (w * (q x * r x)) :=
      sum_le_sum_of_subset_of_nonneg sub (fun _ _ _ => Real.sqrt_nonneg _)
    _ = _ := by simp_rw [Real.sqrt_mul hw, mul_sum]

/-- A bounded first absolute count deviation suffices for every fixed
nonempty character. r counts the sites before the last addition. -/
theorem sliceStep (n r t a b c : ℝ) (hr : 0 ≤ r) (hn : r ≤ n)
    (ha : |a| ≤ 1) (hb : |b| ≤ 1)
    (h : (n-r)*c = t*b - r*a) :
    (n-r)*|c| ≤ |t| + r := by
  calc
    _ = |t*b - r*a| := by rw [← h, abs_mul, abs_of_nonneg (sub_nonneg.mpr hn)]
    _ ≤ |t*b| + |r*a| := abs_sub _ _
    _ ≤ _ := by
      rw [abs_mul, abs_mul, abs_of_nonneg hr]
      exact add_le_add (mul_le_of_le_one_right (abs_nonneg t) hb)
        (mul_le_of_le_one_right hr ha)

#print axioms restrictAffinity
#print axioms sliceStep
end SliceReview
