import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace TrafficGap

/-- On the requested sites the two reveal marginals are fixed and
only their intersection may vary. A concave payoff is worst at nesting. -/
theorem nested (a b c z : ℝ) (hz : z ≤ 1 / 8) (concave : a+c ≤ 2*b) :
    a/4 + 5*b/8 + c/8 ≤
      (1/8+z)*a + (7/8-2*z)*b + z*c := by
  nlinarith only [mul_nonneg (sub_nonneg.mpr hz) (sub_nonneg.mpr concave)]

/-- On unrequested sites the payload price pays for the predictor
except for a common constant. An inactive atom already has nonnegative price. -/
theorem off (h j slope : ℝ) (hj : 0 ≤ j) (hs : slope ≤ 4/3) :
    h-2 ≤ h+(4/3)*j-(2+slope*j) := by
  nlinarith [mul_le_mul_of_nonneg_right hs hj]

/-- Collect all binary logarithm coefficients of the traffic gap. -/
theorem collect (a b c : ℝ) :
    let h := a-2/3
    let req := 3-7*c/8
    let lower := req + (7/8)*(h+7/6+(a-2)/4+
      5*(2*a-1-b)/8+(3+a-2*b)/8)+(h-2)/8
    let upper := h+7/6-1/16+(2-a)/16
    768*(lower-upper) = 1448+1140*a-588*b-672*c := by
  dsimp
  ring

theorem exactGap : (5:ℕ)^588 * 7^672 < 2^1445 * 3^1140 := by
  norm_num

#print axioms nested
#print axioms off
#print axioms collect
#print axioms exactGap
end TrafficGap
