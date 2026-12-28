import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Piecewise
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! At a compulsory choice, the previously measured masses force one
list entry. No joint experiment on the numerical times of all names. -/
namespace BalanceBits
open Finset

variable (q used : ℕ) (past hit : ℕ → ℝ) (b err : ℝ)

def quota (used i : ℕ) (b : ℝ) : ℝ := if i < used then b else 0

theorem otherHit
    (hist : ∀ i < q, |past i - quota used i b| ≤ err)
    (cap : ∀ i < q, past i + hit i ≤ b + err)
    (order : ∀ i < q, used < i → hit i ≤ past used + err)
    (i : ℕ) (hi : i < q) (hne : i ≠ used) : hit i ≤ 2 * err := by
  rcases lt_or_gt_of_ne hne with lt | gt
  · have h := (abs_le.mp (hist i hi)).1
    rw [quota, if_pos lt] at h
    linarith [cap i hi]
  · have h := (abs_le.mp (hist used (gt.trans hi))).2
    rw [quota, if_neg (lt_irrefl _)] at h
    linarith [order i hi gt]

/-- The mass that can be charged to entries other than the next unused
one is small. If all entries were used, the base itself is small. -/
theorem compulsory (he : 0 ≤ err)
    (other : ∀ i < q, i ≠ used → hit i ≤ 2 * err)
    (required : b ≤ (∑ i ∈ range q, hit i) + err) :
    b ≤ (if used < q then hit used else 0) + (2*(q:ℝ)+1)*err := by
  have le : ∑ i ∈ range q, hit i ≤
      ∑ i ∈ range q, ((if used = i then hit i else 0) + 2*err) := by
    refine sum_le_sum ?_
    intro i hi
    by_cases h : used = i
    · subst i
      rw [if_pos rfl]
      linarith
    · rw [if_neg h, zero_add]
      exact other i (mem_range.mp hi) (Ne.symm h)
  simp only [sum_add_distrib, sum_ite_eq, mem_range, sum_const, card_range, nsmul_eq_mul] at le
  linarith

theorem advance (he : 0 ≤ err) (hu : used < q)
    (hist : ∀ i < q, |past i - quota used i b| ≤ err)
    (cap : ∀ i < q, past i + hit i ≤ b + err)
    (pos : ∀ i < q, 0 ≤ hit i)
    (other : ∀ i < q, i ≠ used → hit i ≤ 2 * err)
    (main : b ≤ hit used + (2*(q:ℝ)+1)*err) (i : ℕ) (hi : i < q) :
    |past i + hit i - quota (used+1) i b| ≤ (2*(q:ℝ)+3)*err := by
  have cost := mul_nonneg (Nat.cast_nonneg (α := ℝ) q) he
  obtain ⟨lo,up⟩ := abs_le.mp (hist i hi)
  by_cases h : i = used
  · subst i
    rw [quota, if_neg (lt_irrefl _)] at lo
    rw [quota, if_pos (Nat.lt_succ_self _)]
    exact abs_le.mpr ⟨by linarith, by linarith [cap used hu]⟩
  · have hh : quota (used+1) i b = quota used i b := by
      unfold quota
      simp only [show i < used+1 ↔ i < used by omega]
    rw [hh]
    exact abs_le.mpr ⟨by linarith [pos i hi], by linarith [other i hi h]⟩

/-- If the list is not exhausted, the first unused entry cannot
simultaneously be before the cut and outside its prefix. -/
theorem finishList (hu : used < q)
    (hist : ∀ i < q, |past i - quota used i b| ≤ err)
    (ends : ∀ i < q, b ≤ past i + err) : b ≤ 2*err := by
  have h := (abs_le.mp (hist used hu)).2
  rw [quota, if_neg (lt_irrefl _)] at h
  linarith [ends used hu]

#print axioms otherHit
#print axioms compulsory
#print axioms advance
#print axioms finishList
end BalanceBits
