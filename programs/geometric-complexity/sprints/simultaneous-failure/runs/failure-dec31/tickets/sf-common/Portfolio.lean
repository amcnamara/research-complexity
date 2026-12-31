import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Local inequalities for the arbitrary-law reference test. -/
namespace HistoryPortfolio
open Finset

/-- At an uncertain bit, compare the wrong old increment with the correct
one. No independence is assumed after the conditioning. -/
theorem uncertain {τ p q a b : ℝ}
    (psum : p + q = 1) (t : 0 ≤ τ) (hp : τ ≤ p) (hq : τ ≤ q)
    (ha : 0 ≤ a) (hb : 0 ≤ b) :
    τ * (p*b + q*a) ≤ p*a + q*b := by
  have tp : τ*p ≤ q := by
    have up : p ≤ 1 := by linarith
    linarith [mul_le_mul_of_nonneg_left up t]
  have tq : τ*q ≤ p := by
    have uq : q ≤ 1 := by linarith
    linarith [mul_le_mul_of_nonneg_left uq t]
  linarith [mul_le_mul_of_nonneg_right tp hb, mul_le_mul_of_nonneg_right tq ha]

/-- Bound the combined losses to tests on the training set and to ambiguity. -/
theorem missing {m y x z u v w p g r b invA j : ℝ}
    (first : m ≤ x + p*g + p*r)
    (dispose : x ≤ z + u + v + w)
    (persist : z ≤ invA*p*g)
    (turn : u ≤ invA*b)
    (amb : v ≤ p*g + j*g)
    (missingEq : y = m-w) :
    y ≤ p*r + ((2+invA)*p+j)*g + invA*b := by linarith

/-- If many independent pivots predict this cell, use the sampling
bound. Otherwise charge the missing pivots. -/
theorem noPrediction {m w prob ε : ℝ}
    (mw : w ≤ m) (e : 0 ≤ ε) (p : prob ≤ 1)
    (many : m ≤ 2*w → prob ≤ ε) (mp : 0 ≤ m) :
    m*prob ≤ m*ε + 2*(m-w) := by
  by_cases h : m ≤ 2*w
  · linarith [mul_le_mul_of_nonneg_left (many h) mp]
  · linarith [mul_le_mul_of_nonneg_left p mp, mul_nonneg mp e]

/-- Count the expected number of selector bits at unresolved cells. -/
theorem unresolved {ι : Type} (s : Finset ι) (prob w : ι → ℝ)
    (m ε : ℝ) (bound : ∀ j ∈ s, m * prob j ≤ m*ε + 2*(m-w j)) :
    m*(∑ j ∈ s, prob j) ≤ (s.card : ℝ)*(m*ε) + 2*∑ j ∈ s, (m-w j) := by
  rw [mul_sum, mul_sum]
  have h := sum_le_sum bound
  rw [sum_add_distrib, Finset.sum_const, nsmul_eq_mul] at h
  exact h

/-- On a uniform exceptional set, the sum of the conditional entropy and
portfolio index entropy bounds its logarithmic size. -/
theorem exception {logSize entropy capacity total δ : ℝ}
    (chain : logSize ≤ capacity + entropy)
    (coded : capacity ≤ (1-δ)*total)
    (small : entropy ≤ (δ/2)*total) :
    logSize ≤ (1-δ/2)*total := by linarith

#print axioms uncertain
#print axioms missing
#print axioms noPrediction
#print axioms unresolved
#print axioms exception
end HistoryPortfolio
