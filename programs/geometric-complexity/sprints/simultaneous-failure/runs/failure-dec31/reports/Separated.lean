import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/-! The finite interval and counting implications in the separated history test.
The existence of a simultaneous choice of probes is proved in the note. -/
namespace SeparatedHistories
open Finset

theorem smallBall : (10:ℕ)^10 < 2^5 * 9^9 ∧ 3^5 * 2^2 < (4:ℕ)^5 := by
  norm_num

theorem atMatch (start z last : ℝ) (ha : start ≤ last) (hb : last ≤ z) : ¬ z < start := by
  linarith

/-- The length in the last unit of a path that avoids the earlier matches. -/
theorem occupied (z last pay : ℝ) (hp : pay ≤ 1) (hz : pay ≤ last - z) :
    pay ≤ last - max z (last - 1) := by
  rw [le_sub_comm, max_le_iff]
  constructor <;> linarith

/-- A subfamily can be chosen after the nonnegative scores are known. -/
theorem retain {α : Type*} (A B : Finset α) (f : α → ℝ)
    (hs : B ⊆ A) (hf : ∀ i, 0 ≤ f i)
    (h : ∑ i ∈ A, f i ≤ 9 * (A.card : ℝ))
    (hsz : (A.card : ℝ) ≤ 2 * (B.card : ℝ)) :
    ∑ i ∈ B, f i ≤ 18 * (B.card : ℝ) := by
  have h' : ∑ i ∈ B, f i ≤ ∑ i ∈ A, f i :=
    sum_le_sum_of_subset_of_nonneg hs (fun i _ _ => hf i)
  linarith

theorem expBudget (s l : ℝ) (hs : 0 ≤ s) (hl : l ≤ 1 + s) :
    l * (64 / (1 + s)) ≤ 64 := by
  rw [← mul_div_assoc]
  apply (div_le_iff₀ (by linarith : 0 < 1 + s)).mpr
  linarith

/-- A common row cannot pay more than once on a single history.
After dropping the first occurrence in each positive list this charge remains. -/
theorem firstDrop (m b total lost mass : ℝ) (ht : mass * m / 32 ≤ total)
    (hl : lost ≤ b) : mass * m / 32 ≤ b + (total - lost) := by
  linarith

#print axioms smallBall
#print axioms atMatch
#print axioms occupied
#print axioms retain
#print axioms expBudget
#print axioms firstDrop
end SeparatedHistories
