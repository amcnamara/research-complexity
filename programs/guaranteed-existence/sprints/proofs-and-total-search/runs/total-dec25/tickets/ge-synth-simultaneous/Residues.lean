import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

namespace Simultaneous

/-- Integral reduction of the shrinking weights with explicit carries. -/
theorem carries (n r : ℤ) (c a b : ℕ → ℤ) (start : c 0 = n + 1)
    (unit : a 0 = 1) (step : ∀ i, a (i+1) = 2*a i - r*b (i+1)) (t : ℕ) :
    (∑ i ∈ Finset.range t, a i * (c i + n - 2*c (i+1))) + a t * (c t - n)
      = 1 + r * ∑ i ∈ Finset.range t, b (i+1) * (n-c (i+1)) := by
  induction t with
  | zero => simp [unit, start]
  | succ i ih =>
    rw [Finset.sum_range_succ, Finset.sum_range_succ, step i]
    linear_combination ih

/-- A real carry requires only the total of the unary SA identity. -/
theorem replace (n c j t : ℤ) (sa : t = 1 + j) :
    (n-c) + c*t = n+c*j := by
  rw [sa]
  ring

/-- If the net vector of a list of splits and the chosen starting board
    agree modulo r up to the desired target, then the final inventory at
    one coordinate can be pruned in complete batches. -/
theorem prune (r final target : ℕ) (small : target < r)
    (balance : final % r = target % r) :
    final = target + r * (final / r) := by
  rw [Nat.mod_eq_of_lt small] at balance
  exact (Nat.mod_add_div final r).symm.trans (by rw [balance])

#print axioms carries
#print axioms replace
#print axioms prune
end Simultaneous
