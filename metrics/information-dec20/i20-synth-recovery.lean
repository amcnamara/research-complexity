import Mathlib.Analysis.SpecialFunctions.BinaryEntropy
import Mathlib.Tactic.Linarith

namespace ReceiverFlag
open Real

private theorem tangent (x y : ℝ) (hx : 0 ≤ x) (hy : 0 < y) :
    x * (log y - log x) ≤ y - x := by
  rcases hx.eq_or_lt with h | h
  · subst x
    simpa using hy.le
  · rw [← log_div hy.ne' h.ne']
    have a := mul_le_mul_of_nonneg_left
      (log_le_sub_one_of_pos (div_pos hy h)) h.le
    rw [mul_sub, mul_div_cancel₀ _ h.ne', mul_one] at a
    exact a

/-- p is the bad-flag probability, q the smaller eigenvalue, and
    c the modulus of the conditional off-diagonal entry. Entropy in nats. -/
theorem entropyDrop (p q c : ℝ) (hp : 0 < p) (half : p ≤ 1/2)
    (hq : 0 ≤ q) (order : q ≤ p)
    (det : q * (1-q) = p * (1-p) - c^2) :
    c^2 * log ((1-p)/p) ≤ binEntropy p - binEntropy q := by
  have a : 0 < 1 - p := by linarith
  have h : c^2 ≤ p - q := by
    nlinarith [mul_nonneg (sub_nonneg.mpr order) (add_nonneg hp.le hq)]
  have ht : 0 ≤ log (1-p) - log p :=
    sub_nonneg.mpr (log_le_log hp (by linarith))
  rw [log_div a.ne' hp.ne']
  apply (mul_le_mul_of_nonneg_right h ht).trans
  simp only [binEntropy, log_inv]
  linarith [tangent q p hq hp, tangent (1-q) (1-p) (by linarith) a]

/-- Constant in the vector approximation after the two norm losses
    are combined. x and y are square roots of the defect sums. -/
theorem errorBudget (x y d : ℝ)
    (h : x^2 + y^2 ≤ 3*d) : (2*x+3*y)^2 ≤ 49*d := by
  have hd : 0 ≤ d := by nlinarith
  nlinarith [sq_nonneg (3*x-2*y)]

theorem gain (e a w d r : ℝ)
    (bound : e ≤ a + 2*w - d + 14*r)
    (hw : 0 ≤ w) (hd : 0 ≤ d) (hr : r^2 ≤ w*d) :
    e ≤ a + 51*w := by
  have aux : 14*r ≤ 49*w+d := by
    by_contra! h
    have a1 := mul_pos (sub_pos.mpr h) (show 0 < 14*r+(49*w+d) by linarith)
    nlinarith [sq_nonneg (49*w-d)]
  linarith

#print axioms entropyDrop
#print axioms errorBudget
#print axioms gain
end ReceiverFlag
