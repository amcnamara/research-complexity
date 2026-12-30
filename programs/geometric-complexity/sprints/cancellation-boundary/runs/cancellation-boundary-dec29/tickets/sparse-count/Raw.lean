import Mathlib.Data.Int.Basic
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SparseRaw

/-- The two endpoint terms and a monotone run of prefixes telescope.
    The order of the two tested positions can be reversed. -/
theorem telescope (a b low high : ℤ) (l : a ≤ low) (m : low ≤ high)
    (h : high ≤ 1-b) :
    |low-a| + |high-low| + |1-b-high| = 1-a-b := by
  rw [abs_of_nonneg (sub_nonneg.mpr l), abs_of_nonneg (sub_nonneg.mpr m),
      abs_of_nonneg (sub_nonneg.mpr h)]
  ring

/-- On every mixed generator the two pair choices coincide and the
    assigned copy-chain cost vanishes. -/
theorem recover (a b pair c d : ℤ)
    (hc : c = (1-a-pair)+(1-b-pair)) (hd : d = 0) :
    2-a-b-c-4*d = 2*pair := by linarith

/-- The displayed bit is the second position. Only two substitutions
    can reduce the naive disagreement price, each by at most d. -/
theorem pay (d left right trueLoss : ℤ) (hl : -d ≤ left) (hr : -d ≤ right) :
    trueLoss+2*d ≤ 4*d+trueLoss+left+right := by linarith

/-- The end-to-end mismatch fixes the parity of the number of flips. -/
theorem glue (a b c : ℤ) (ha : a = 0 ∨ a = 1)
    (hb : b = 0 ∨ b = 1) (hc : c = 0 ∨ c = 1) :
    (|a-b|+|b-c|)%2 = |a-c| := by
  rcases ha with rfl | rfl <;> rcases hb with rfl | rfl <;>
    rcases hc with rfl | rfl <;> decide

#print axioms telescope
#print axioms recover
#print axioms pay
#print axioms glue
end SparseRaw
