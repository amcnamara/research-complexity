import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace BankRows
open Finset

/-- Shift a pair price by label offsets so it vanishes on the selected words.
The optimizer's translation cancels when the two slacks are compared. -/
theorem shift (x y a b pay cost up down h : ℝ)
    (hp : up = h - pay - cost - (x*y-a*b))
    (hm : down = h - pay - cost + (x*y-a*b)) :
    (down-up)/2 = x*y-a*b := by
  linarith

/-- A positive column coordinate at a winner rules out the row. -/
theorem remove {ι : Type*} (s : Finset ι) (f z : ι → ℝ)
    (hf : ∀ i ∈ s, 0 ≤ f i) (hz : ∀ i ∈ s, 0 ≤ z i)
    (h : ∑ i ∈ s, f i * z i = 0) {i : ι} (hi : i ∈ s) (pos : 0 < z i) :
    f i = 0 := by
  have le : f i * z i ≤ ∑ j ∈ s, f j * z j :=
    single_le_sum (f := fun j => f j * z j)
      (fun j hj => mul_nonneg (hf j hj) (hz j hj)) hi
  apply le_antisymm _ (hf i hi)
  exact le_of_not_gt (fun hp => (not_lt.mpr (le.trans_eq h)) (mul_pos hp pos))

/-- Each charged choice deletes at least t+1 distinct remaining slots. -/
theorem budget (before after cost later t : ℕ)
    (paid : t+1 ≤ cost) (split : cost+after = before)
    (next : later*(t+1) ≤ after) : (later+1)*(t+1) ≤ before := by
  rw [add_mul, one_mul]
  omega

/-- The coefficient bound for classifying one more label. -/
theorem branch (a b v n low high x y : ℕ) (lo : low ≤ v*a)
    (hi : high ≤ n*b) (left : a ≤ x) (right : b ≤ y) :
    low+high ≤ v*x+n*y :=
  Nat.add_le_add (lo.trans (Nat.mul_le_mul_left _ left))
    (hi.trans (Nat.mul_le_mul_left _ right))

/-- A nonzero difference on a bit has a nonzero endpoint. -/
theorem step (a b : ℝ) (h : b-a ≠ 0) : a ≠ 0 ∨ b ≠ 0 := by
  by_cases ha : a = 0
  · right
    simpa [ha] using h
  · exact Or.inl ha

end BankRows
