import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/-! The local loss estimates in blocks.md. All mask hits are integers. -/
namespace OuterBlocks

def g (n : ℤ) : ℤ := (n - 1) * (n - 2)

theorem integerGap (n : ℤ) : 0 ≤ g n := by
  unfold g
  by_cases h : n ≤ 1
  · exact mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
  · exact mul_nonneg (by omega) (by omega)

/-- Positions in four common ordered bins. The backward edges have both
selected literals on. The middle forward edge has both off. -/
theorem chain (b a d c : ℤ)
    (hb : 0 ≤ b) (ha : 0 ≤ a) (hd : 0 ≤ d) (hc : 0 ≤ c) :
    2 ≤ g (2 + b + a) + g (b + c) + g (2 + d + c) := by
  have hn := integerGap (b + c)
  have hn1 := integerGap (2 + b + a)
  have hn2 := integerGap (2 + d + c)
  by_cases hx : b ≥ 1
  · have h : 2 ≤ g (2 + b + a) := by
      unfold g
      exact le_trans (show (2 : ℤ) ≤ 2 * 1 by decide)
        (mul_le_mul (by omega) (by omega) (by omega) (by omega))
    omega
  by_cases hy : c ≥ 1
  · have h : 2 ≤ g (2 + d + c) := by
      unfold g
      exact le_trans (show (2 : ℤ) ≤ 2 * 1 by decide)
        (mul_le_mul (by omega) (by omega) (by omega) (by omega))
    omega
  have he : b + c = 0 := by omega
  rw [he]
  have hg : g 0 = 2 := by decide
  omega

/-- Twice the loss times m dominates six times the number of triples hit. -/
theorem triples (m y z : ℤ) (hm : y ≤ m) (hy : 0 ≤ y) (hz : 0 ≤ z) :
    y * (y - 1) * (y - 2) ≤ m * g (y + z) := by
  have hm0 : 0 ≤ m := hy.trans hm
  by_cases h : y ≤ 2
  · have left : y * (y - 1) * (y - 2) = 0 := by
      rcases (show y = 0 ∨ y = 1 ∨ y = 2 by omega) with rfl|rfl|rfl <;> decide
    rw [left]
    exact mul_nonneg hm0 (integerGap _)
  rw [mul_assoc]
  exact mul_le_mul hm (mul_le_mul (by omega) (by omega) (by omega) (by omega))
    (integerGap _) hm0

theorem pairBudget (m : ℝ) (hm : 3 ≤ m) :
    m * (m - 1) / 6 ≤ (m - 1) * (m - 2) / 2 := by
  nlinarith [mul_nonneg (show 0 ≤ m - 1 by linarith) (show 0 ≤ m - 3 by linarith)]

theorem absorb (p m error : ℝ) (hm : 0 ≤ m)
    (hp : m / (3 * 65536) ≤ p)
    (he : -(4 * m / 1048576) ≤ error) : 0 ≤ p + error := by
  linarith

/-- Failure probability per specified bin in a triple of independently
colored selectors, integrated without independence between triples. -/
theorem base : (127 / 128 : ℝ) ^ 128 * 2 < 1 := by norm_num

#print axioms integerGap
#print axioms chain
#print axioms triples
#print axioms pairBudget
#print axioms absorb
#print axioms base
end OuterBlocks
