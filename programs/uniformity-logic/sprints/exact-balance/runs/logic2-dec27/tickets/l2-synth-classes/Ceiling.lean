import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/- At one test, L and U are the tails at a third and two thirds.
   The interval has left endpoint W and width T. -/
namespace CeilingScores

theorem falseYes (W L e : ℝ) (h : 0 ≤ e) (small : W ≤ L+e) :
    max (W-L) 0 ≤ e := by
  apply max_le <;> linarith

theorem falseNo (W T U e : ℝ) (h : 0 ≤ e) (large : U ≤ W+T+e) :
    max (U-W-T) 0 ≤ e := by
  apply max_le <;> linarith

theorem separation (W T L U e : ℝ)
    (lo : L ≤ 1/16) (hi : 15/16 ≤ U) (overflow : T ≤ 1/4 + e) :
    5/8 - e ≤ max (W-L) 0 + max (U-W-T) 0 := by
  linarith [le_max_left (W-L) (0 : ℝ), le_max_left (U-W-T) (0 : ℝ)]

/- An exact half envelope would allow symmetric difference at most
   twice the one-sided error on a half set. -/
theorem twoSided (left right common : ℝ) (le : right ≤ left) :
    left - common + (right - common) ≤ 2*(left - common) := by linarith

#print axioms falseYes
#print axioms falseNo
#print axioms separation
#print axioms twoSided
end CeilingScores
