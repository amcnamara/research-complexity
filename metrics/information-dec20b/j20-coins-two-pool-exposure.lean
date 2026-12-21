import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace TwoPoolExposure

/-- Separation after clearing the positive denominators of both ratios. -/
theorem slopes (x : ℝ) (a : 1/3 ≤ x) (b : x ≤ 3/8) :
    20*x < 7*(1+x^2) ∧ 7*(3+x^4) < 20*(1+x^2) := by
  have l : (1:ℝ)/9 ≤ x^2 := by nlinarith
  have h : x^2 ≤ (9:ℝ)/64 := by nlinarith
  have t : x^4 ≤ (81:ℝ)/4096 := by nlinarith [mul_self_le_mul_self (sq_nonneg x) h]
  constructor <;> linarith

/-- The term involving the second rate cancels in the difference. -/
theorem isolate (g g' h a b y : ℝ) (ha : a = b*y) :
    b*(g+h)-(a*g'+b*h) = b*(g-y*g') := by rw [ha]; ring

/-- Iterating the noisy dilation inverse. The grid can be cut at any depth. -/
theorem unwind (e d : ℕ → ℝ) (y : ℝ)
    (step : ∀ i, e i = d i + y * e (i+1)) :
    ∀ k i : ℕ, e i = (Finset.range k).sum (fun j => y^j*d (i+j)) + y^k*e (i+k) := by
  intro k
  induction k with
  | zero => intro i; simp
  | succ k ih =>
    intro i
    rw [Finset.sum_range_succ, pow_succ, ← Nat.add_assoc, ih i, step (i+k)]
    ring

#print axioms slopes
#print axioms isolate
#print axioms unwind
end TwoPoolExposure
