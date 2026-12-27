import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Algebra.Order.GroupWithZero.Unbundled.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/-! The joint nonpositive tail of two stars with overlapping reads. -/
namespace GridMenu

/-- With only shared signs remaining, both scores move together. -/
def shared : ℕ → ℤ → ℤ → ℚ
  | 0, x, y => if x ≤ 0 ∧ y ≤ 0 then 1 else 0
  | j+1, x, y =>
    (3 * shared j (x+1) (y+1) + shared j (x-1) (y-1)) / 4

/-- Each of p pairs consists of independent signs, one at each star.
Then the j remaining signs enter both scores. -/
def both : ℕ → ℕ → ℤ → ℤ → ℚ
  | 0, j, x, y => shared j x y
  | p+1, j, x, y =>
    (9 * both p j (x+1) (y+1) + 3 * both p j (x+1) (y-1)
      + 3 * both p j (x-1) (y+1) + both p j (x-1) (y-1)) / 16

/-- The potential at z = -(x+y)/2 absorbs arbitrarily many common signs. -/
theorem shared_le (j : ℕ) (x y z : ℤ) (hz : x + y + 2*z = 0) :
    shared j x y ≤ (3 : ℚ) ^ z := by
  induction j generalizing x y z with
  | zero =>
    rw [shared]
    split
    · exact one_le_zpow₀ (by norm_num) (by omega)
    · exact zpow_nonneg (by norm_num) _
  | succ j ih =>
    have up := ih (x+1) (y+1) (z-1) (by omega)
    have down := ih (x-1) (y-1) (z+1) (by omega)
    rw [zpow_sub_one₀ (by norm_num : (3 : ℚ) ≠ 0)] at up
    rw [zpow_add_one₀ (by norm_num : (3 : ℚ) ≠ 0)] at down
    rw [shared]
    linarith only [up, down]

/-- Each pair of exclusive signs instead multiplies the bound by 3/4. -/
theorem both_le (p j : ℕ) (x y z : ℤ) (hz : x + y + 2*z = 0) :
    both p j x y ≤ (3/4 : ℚ)^p * 3^z := by
  induction p generalizing x y z with
  | zero =>
    simpa [both] using shared_le j x y z hz
  | succ p ih =>
    have pp := ih (x+1) (y+1) (z-1) (by omega)
    have pm := ih (x+1) (y-1) z (by omega)
    have mp := ih (x-1) (y+1) z (by omega)
    have mm := ih (x-1) (y-1) (z+1) (by omega)
    rw [zpow_sub_one₀ (by norm_num : (3 : ℚ) ≠ 0)] at pp
    rw [zpow_add_one₀ (by norm_num : (3 : ℚ) ≠ 0)] at mm
    rw [both, pow_succ]
    linarith only [pp, pm, mp, mm]

/-- Two adjacent four-edge stars with t replies per edge. -/
theorem adjacent (t : ℕ) : both (3*t) t 0 0 ≤ (3/4 : ℚ)^(3*t) := by
  simpa using both_le (3*t) t 0 0 0 (by decide)

/-- Even at one reply per edge, the product of the marginal tails is too low. -/
theorem one_reply :
    both 3 1 0 0 = 1669 / 16384 ∧ (67/256 : ℚ)^2 < both 3 1 0 0 := by
  norm_num [both, shared]

#print axioms one_reply
#print axioms shared_le
#print axioms both_le
#print axioms adjacent
end GridMenu
