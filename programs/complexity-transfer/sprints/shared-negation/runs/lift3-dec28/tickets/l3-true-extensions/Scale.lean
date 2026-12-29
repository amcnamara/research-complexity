import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! A state can have many child states, each itself using many facts.
Bound the product of both counts and the cost per fact. -/
namespace TrueExtensions

theorem strict_example (s n : ℕ) (hs : 1 ≤ s) (hn : 64 * s^3 ≤ n) :
    s * (2 * (12*s) * s + s) + s + (2 * (12*s) + s) < n := by
  have square : s ≤ s^2 := by nlinarith
  have cube : s^2 ≤ s^3 := by nlinarith [Nat.mul_le_mul_left s square]
  nlinarith

theorem strict_general (f l s t b n : ℕ) (hn : 0 < n)
    (budget : 1000 * (1 + f*l) * t ≤ n) (loss : 12*b ≤ t)
    (support : 4 * ((f+1)*s) ≤ n) :
    f * (2*t*l + s) + s + 2*t + b < n := by
  nlinarith [Nat.zero_le (f*l*t)]

#print axioms strict_example
#print axioms strict_general
end TrueExtensions
