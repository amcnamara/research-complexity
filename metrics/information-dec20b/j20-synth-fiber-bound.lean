import Mathlib.Data.Real.Archimedean
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace FiberBound

theorem persistent (t : ℝ) :
    ((1/2 + t)^2 + (1/2 - t)^2)/2 - (1/2)^2 = t^2 := by
  ring

theorem obstruction (t r : ℝ) (ht : 0 < t)
    (hcov : ∀ k : ℕ, t^2 ≤ 2 * (2*r)^k) : 1/2 ≤ r := by
  by_contra! h
  obtain ⟨k, hk⟩ := exists_pow_lt_of_lt_one
    (show 0 < t^2/2 by nlinarith) (show 2*r < 1 by linarith)
  linarith [hcov k]

theorem joint (a b : ℝ) : (a+b)^2 ≤ 2*(a^2+b^2) := by
  nlinarith [sq_nonneg (a-b)]

#print axioms persistent
#print axioms obstruction
#print axioms joint
end FiberBound
