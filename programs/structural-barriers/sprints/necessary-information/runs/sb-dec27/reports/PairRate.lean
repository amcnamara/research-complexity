import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-! A conditional posterior on letters, and the two error budgets. -/
namespace PairRate
open Finset
variable {ι : Type} [Fintype ι]

/-- Compare deviation from the mean with absolute differences on ordered pairs.
The diagonal terms vanish, so this also applies to a draw of distinct letters. -/
theorem pair_deviation (p : ι → ℝ) (total : ∑ i, p i = 1)
    (b : ℝ) (card : (Fintype.card ι : ℝ) = b) (hb : 1 < b) :
    b * (∑ i, |p i - 1/b|) ≤ ∑ i, ∑ j, |p i - p j| := by
  have pos : 0 < b := by linarith
  rw [mul_sum]
  apply sum_le_sum
  intro i _
  have h : b * (p i - 1/b) = ∑ j, (p i - p j) := by
    rw [sum_sub_distrib, total, sum_const, card_univ, nsmul_eq_mul, card]
    field_simp
    exact mul_comm _ _
  calc
    _ = |b * (p i - 1/b)| := by rw [abs_mul, abs_of_pos pos]
    _ ≤ _ := by rw [h]; exact abs_sum_le_sum_abs _ _

theorem swapped (x y : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) :
    2 * (x+y) * |x / (x+y) - 1/2| = |x-y| := by
  by_cases h : x+y = 0
  · have a : x = 0 := by linarith
    have b : y = 0 := by linarith
    simp [a,b]
  have pos : 0 ≤ 2 * (x+y) := by linarith
  rw [← abs_of_nonneg pos, ← abs_mul]
  congr 1
  field_simp
  ring

theorem gate (member outsider : ℝ)
    (hp : member ≤ 1/4) (ho : outsider ≤ 4/16) :
    member + (1-member)*outsider ≤ 7/16 := by
  have bound := mul_le_mul_of_nonneg_left ho (show 0 ≤ 1-member by linarith)
  linarith

theorem false_bit (pass hit : ℝ) (lo : 0 ≤ pass)
    (hi : pass ≤ 7/16) (hh : hit ≤ 3/4) :
    pass * hit < 1/3 := by
  linarith [mul_le_mul_of_nonneg_left hh lo]

end PairRate
