import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Abel

namespace AffineTerms

/-- The two paid duals and the free contrast on an arbitrary nonempty flat.
    u is relative size, v is the signed count divided by t. The rank cases
    are the whole space, a hyperplane, and codimension at least two. -/
theorem tests {t u v : ℝ} (ht : 2 ≤ t) (hu : 0 ≤ u)
    (hv : -(1/2) ≤ v) (hc : v ≤ t*u) (h : v ≤ 1)
    (ranks : (u = 1 ∧ v = 1) ∨ (u = 1/2 ∧ 0 ≤ v) ∨ u ≤ 1/4) :
    |2*u-v| ≤ 1 ∧ |2*t*u-(t+4)*v| ≤ t+2 ∧
    |u-v| ≤ max (1 - 1/t) (3/4) := by
  have ht0 : 0 < t := by linarith
  have top : 2*u-v ≤ 1 ∧ 2*t*u-(t+4)*v ≤ t+2 ∧ u-v ≤ 3/4 := by
    rcases ranks with ⟨rfl,rfl⟩ | ⟨rfl,hv0⟩ | hsmall
    · constructor
      · norm_num
      · constructor <;> linarith
    · have hp := mul_nonneg ht0.le hv0
      constructor
      · linarith
      · constructor <;> linarith
    · have h1 := mul_le_mul_of_nonneg_left hsmall ht0.le
      have h2 := mul_le_mul_of_nonneg_left hv ht0.le
      constructor
      · linarith
      · constructor <;> linarith
  have low : v-u ≤ 1 - 1/t := by
    have ht1 : 0 ≤ t-1 := by linarith
    have hp := mul_le_mul_of_nonneg_left h ht1
    have hn : 1/t ≤ 1-(v-u) := by
      rw [div_le_iff₀ ht0]
      nlinarith
    linarith
  have htv := mul_le_mul_of_nonneg_left h ht0.le
  refine ⟨abs_le.mpr ⟨by linarith, top.1⟩,
    abs_le.mpr ⟨by nlinarith, top.2.1⟩, abs_le.mpr ⟨?_, ?_⟩⟩
  · have hm : 1 - 1/t ≤ max (1 - 1/t) (3/4) := le_max_left _ _
    linarith
  · exact top.2.2.trans (le_max_right _ _)

/-- Each cut point has one charged row predicate per record. The step
    sequence may be any Boolean-valued trajectory. -/
theorem prefix_error (l : ℕ) (colour truth approx : ℕ → ℝ) (δ : ℝ)
    (hc : ∀ i < l, |colour i| ≤ 1)
    (he : ∀ i ≤ l, |approx i - truth i| ≤ δ) :
    |(∑ i ∈ Finset.range l, colour i * (approx i - approx (i+1))) -
     (∑ i ∈ Finset.range l, colour i * (truth i - truth (i+1)))| ≤
        l * (δ+δ) := by
  rw [← Finset.sum_sub_distrib]
  refine (Finset.abs_sum_le_sum_abs _ _).trans ?_
  have hbound : (∑ _i ∈ Finset.range l, (δ+δ)) = (l : ℝ) * (δ+δ) := by simp
  rw [← hbound]
  refine Finset.sum_le_sum (fun i hi => ?_)
  have h := Finset.mem_range.mp hi
  rw [← mul_sub, abs_mul]
  refine (mul_le_of_le_one_left (abs_nonneg _) (hc i h)).trans ?_
  rw [show approx i - approx (i+1) - (truth i - truth (i+1)) =
        approx i - truth i - (approx (i+1) - truth (i+1)) by abel]
  exact (abs_sub _ _).trans (add_le_add (he i h.le) (he (i+1) h))

#print axioms tests
#print axioms prefix_error
end AffineTerms
