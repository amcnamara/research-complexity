import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Algebra.Order.Ring.Basic

namespace DrawCheck

theorem slope (x : ℝ) (lo : 0 ≤ x) (hi : x ≤ 1/100) :
    (1+x)^9 ≤ 1+10*x := by
  have h := pow_le_pow_left₀ (show (0 : ℝ) ≤ 1+x by linarith)
    (show 1+x ≤ 101/100 by linarith) 8
  have h' : 9*(1+x)^8 ≤ 10 := by linarith
  have h'' : (1+x)^9 ≤ 1 + x*(9*(1+x)^8) := by
    have u : ∀ i : ℕ, 0 ≤ x^i := fun i => pow_nonneg lo i
    linarith [u 2,u 3,u 4,u 5,u 6,u 7,u 8,u 9]
  nlinarith

theorem odds (x y : ℝ) (h : x^9 ≤ y) (pos : 0 ≤ x) :
    100*x ≤ (13/20)*(99+100*x+y) := by
  by_cases small : x ≤ 7/4
  · linarith [pow_nonneg pos 9]
  · have h8 := pow_le_pow_left₀ (show (0 : ℝ) ≤ 7/4 by norm_num)
      (le_of_not_ge small) 8
    have h9 := mul_le_mul_of_nonneg_right h8 pos
    linarith

#print axioms slope
#print axioms odds
end DrawCheck
