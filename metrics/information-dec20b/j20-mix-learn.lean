import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace PairLearning

/-- Sum of error terms for a perturbed fixed-point iteration. -/
theorem contraction (n : ℕ) (e : ℕ → ℝ) (a : ℝ)
    (step : ∀ i, e (i+1) ≤ e i / 2 + a) (ha : 0 ≤ a) :
    e n ≤ e 0 * (1/2)^n + 2*a := by
  induction n with
  | zero => simp; linarith
  | succ i ih =>
    rw [pow_succ]
    linarith [step i]

/-- Integrated inverse error. The leading term is tested directionally,
    the second term can afford the full Euclidean loss. -/
theorem budget (n lead noise rem num eps : ℝ) (hn : 0 ≤ n)
    (hl : lead ≤ eps/4) (he : n*noise^2 ≤ eps/16)
    (hr : rem ≤ 4*noise^2) (hc : n*num ≤ eps/4) :
    lead + n*(rem+num) ≤ 3*eps/4 := by
  nlinarith [mul_le_mul_of_nonneg_left hr hn]

/-- A large pair of score gaps after restriction, even for
    parameters whose individual entries vanish quadratically. -/
theorem spike (c ε : ℝ) (he : 0 < ε) (hl : -1/2 ≤ c) (hu : c ≤ 1/2) :
    3 * ε ≤ (32*ε)*(1-c^2)/8 := by
  have hs : 0 ≤ 1/4 - c^2 := by
    nlinarith [mul_nonneg (sub_nonneg.mpr hu) (sub_nonneg.mpr hl)]
  nlinarith [mul_nonneg he.le hs]

/-- A common normalizing constant cannot change oscillation. -/
theorem pairDifference (a b c d u v : ℝ) :
    ((a+u)-(b+v))-((c+u)-(d+v)) = (a-b)-(c-d) := by ring

#print axioms contraction
#print axioms budget
#print axioms spike
#print axioms pairDifference
end PairLearning
