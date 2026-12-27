import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.IntervalCases

/-! Arithmetic for the centered test, the later-step event and the
mixture of two erasure channels. Conditional expectations, spectral
bounds, and communication protocols are handled in the note. -/
namespace MeanRange

theorem fiveCounts (k : ℕ) (hk : k ≤ 5) :
    (k:ℝ)/5 * (1-k/5) ≤ 2/5 * (k/5) + 2/25 := by
  interval_cases k <;> norm_num

theorem sixCounts (k : ℕ) (hk : k ≤ 6) (u : ℝ)
    (lo : 3162/1000 ≤ u) (hi : u ≤ 3163/1000) :
    (k:ℝ)/6 * (1-k/6) ≤ 2/9 + 2*u/15 * (k/6 - 1/3) := by
  interval_cases k <;> norm_num <;> linarith

theorem five (a v y : ℝ) (ha : 0 ≤ a) (hv : v ≤ 2/5*a+2/25)
    (hy : y^2 ≤ 4*v) : (y-a)/3 ≤ 1/5 := by
  by_contra! hc
  nlinarith [sq_nonneg (a-1/5)]

theorem six (a v y u : ℝ) (ha : 0 ≤ a) (hu : u^2=10) (lo : 3 ≤ u)
    (hv : v ≤ 2/9 + 2*u/15*(a-1/3)) (hy : y^2 ≤ 5*v) :
    (y-a)/3 ≤ (u-1)/9 := by
  by_contra! hc
  have le : (a+(u-1)/3)^2 ≤ y^2 := by
    nlinarith only [mul_nonneg (show 0 ≤ y-(a+(u-1)/3) by linarith)
      (show 0 ≤ y+(a+(u-1)/3) by linarith)]
  nlinarith only [le, hu, hv, hy, sq_nonneg (a-1/3),
    mul_pos (show 0 < y-(a+(u-1)/3) by linarith) (show 0 < y+(a+(u-1)/3) by linarith)]

theorem window :
    (551/100 : ℝ)*(283/1000)^2 < (2*(1/3-1/10000))^2 ∧
    (97/1000 : ℝ)*(1-100/551) < (1-1/125)*(283/1000)^2 := by
  norm_num

theorem mixture :
    let p : ℝ := 139/200*(74/125) + 61/200*(837/1000)
    let q : ℝ := 139/200*(1/5+(74/125-1/5)^3/(4*(1/5)*(4/5))) +
      61/200*(2/7+(837/1000-2/7)^3/(6*(2/7)*(5/7)))
    (1-1/65536)*p > 2/3 ∧ q < 1/3 ∧ (139*5+61*7 : ℝ)/200 = 561/100 := by
  norm_num

#print axioms fiveCounts
#print axioms sixCounts
#print axioms five
#print axioms six
#print axioms window
#print axioms mixture
end MeanRange
