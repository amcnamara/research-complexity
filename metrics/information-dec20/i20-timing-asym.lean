import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace OrbitGap
open Finset

/-- Three-cell predictor. The probabilities split the requested prior
as 3/4 reveal and 1/4 blank, and the complement as e,d-e,1-d. -/
theorem score (f r d e cost : ℝ) (he : 0 ≤ e) (hc : cost ≤ 1/20)
    (forward : 12*(1+d) + 60*(3/4+e) ≤ f)
    (reverse : 1-((3/4)*cost+1/4+5*e+(d-e))/2 ≤ r) :
    517/160 ≤ r + f/24 := by
  linarith

/-- The two payload groups have a joint forward budget for every split. -/
theorem payload (n k l b a t : ℝ) (count : 2*l ≤ n)
    (cover : a ≤ 5*k/4) (reveals : b ≤ (3/4)*(l-k)+t) :
    n + 96*a + 160*b ≤ 61*n+160*t := by
  linarith

/-- A fixed total forward information constraint forces excess reverse
receiver information as well, after scaling by success. -/
theorem separate (x y f r β : ℝ) (hb : 0 < β)
    (line : 517/160 ≤ r + f/24)
    (forward : β*f ≤ x) (reverse : β*r ≤ y)
    (bound : x ≤ β*61) : β*(5/8) < y := by
  nlinarith only [hb, forward, reverse, bound, mul_le_mul_of_nonneg_left line hb.le]

theorem arithmetic :
    4^4 * (50:ℕ)^4 < 27^4 * 5^5 ∧
    (77:ℕ)^8 < 2^5 * 50^8 ∧
    (32:ℕ)^20 < 2 * 31^20 ∧
    (3:ℕ)^8 < 2^5 * 2^8 ∧
    (9:ℕ)^3*3*2^4 < 3^4*4^3*8 := by
  norm_num

#print axioms score
#print axioms payload
#print axioms separate
#print axioms arithmetic
end OrbitGap
