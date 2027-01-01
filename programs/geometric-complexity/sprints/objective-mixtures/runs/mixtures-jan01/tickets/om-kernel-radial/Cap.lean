import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace RadialCap

-- At one digit with all previous pairings tied, positivity of the
-- admissible reading bounds this integer digit.
theorem accepted (need m : ℤ) (theta allowance err gap : ℝ)
    (h : 0 ≤ theta - need + err)
    (he : err ≤ allowance) (hg : 0 < gap)
    (hc : theta + allowance ≤ m + 1 - gap) : need ≤ m := by
  by_contra hn
  have h' : (m:ℝ) + 1 ≤ need := by
    exact_mod_cast (show m+1 ≤ need by omega)
  linarith

-- The gap is smaller than any strictly positive cap gap on actual vertices.
theorem predecessor (q p a next cut H gap : ℝ)
    (ha : 0 < a)
    (finiteGap : q*p/a + H*(next/a) < cut →
      q*p/a + H*(next/a) ≤ cut-gap)
    (reject : ¬ q*p/a + H*(next/a) ≤ cut-gap) :
    -H*next ≤ q*p-a*cut := by
  have lower := le_of_not_gt (mt finiteGap reject)
  rw [← mul_div_assoc, ← add_div, le_div_iff₀ ha] at lower
  linarith

theorem cancel (B p earlier base q a : ℝ) (ha : a ≠ 0) (hb : B ≠ 0)
    (hp : p = B*base - earlier) :
    (q*p/a + q*earlier/a)/B = q*base/a := by
  rw [hp]
  field_simp
  ring

-- Directional unrolling with a one-sided bounded copy of the old remainder.
theorem step (p r x cost bound q a cut need : ℝ)
    (hq : 0 ≤ q) (hr : r ≤ p) (hp : p ≤ x)
    (hbound : bound ≤ q*r-a*cut) (hc : cost = q*x-a*need) :
    bound+a*(cut-need) ≤ cost := by
  nlinarith [mul_le_mul_of_nonneg_left (hr.trans hp) hq]

theorem strict (a next H C cut need bound cost err : ℝ)
    (ha : 0 < a) (hn : 0 ≤ next) (hc : 2*H < C) (con : C*next ≤ a)
    (hgap : 1 ≤ cut - need) (he : -H*next ≤ err)
    (hl : -H*next ≤ bound)
    (hs : bound+a*(cut-need) ≤ cost) : 0 < cost+err := by
  have h : 2*H*next < a := by
    rcases eq_or_lt_of_le hn with hz|hz
    · rw [← hz, mul_zero]
      exact ha
    · exact lt_of_lt_of_le (mul_lt_mul_of_pos_right hc hz) con
  nlinarith [mul_le_mul_of_nonneg_left hgap ha.le]

theorem terminal (bound H cost err : ℝ)
    (he : |err| ≤ H*0)
    (hl : -H*0 ≤ bound) (hs : bound ≤ cost) : 0 ≤ cost+err := by
  have := neg_le_abs err
  linarith

theorem low (a H cap q r cut : ℝ)
    (ha : 0 ≤ a) (hq : 0 ≤ q)
    (hr : -H*a ≤ r) (hc : cut + H*q ≤ cap) :
    0 ≤ q*r - a*cut + cap*a := by
  nlinarith [mul_le_mul_of_nonneg_left hr hq, mul_le_mul_of_nonneg_left hc ha]

#print axioms accepted
#print axioms predecessor
#print axioms cancel
#print axioms step
#print axioms strict
#print axioms terminal
#print axioms low

end RadialCap
