import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Stability at the minimum message rate. p is one erased-letter law
given (input, message, seed). r is its mass at a mode. f is the probability
of the chosen valid letter after replacing an invalid report. -/
namespace SeedThreshold
open Finset

/-- Clearing denominators in a branch with a new reveals, b common
erasures, c disagreements, at most n surviving assignments. -/
theorem branchWeight (a b c n : ℕ) (hc : c ≤ b)
    (hn : n ≤ 2^c * 3^(b-c)) :
    3^a * n * 3^c ≤ 3^(a+b) * 2^c := by
  calc
    _ ≤ 3^a * (2^c * 3^(b-c)) * 3^c :=
      Nat.mul_le_mul_right _ (Nat.mul_le_mul_left _ hn)
    _ = 3^a * (3^(b-c) * 3^c) * 2^c := by ring
    _ = _ := by rw [← pow_add, Nat.sub_add_cancel hc, ← pow_add]

theorem modalCost (p : Fin 4 → ℝ) (r f l : ℝ)
    (hn : ∀ i, 0 ≤ p i) (hu : ∑ i, p i = 1)
    (hm : ∀ i, p i ≤ r) (hf : 2/3 * r ≤ f) :
    f * (l - 1) + (1 - f) * (l + 1) ≤
      l - 1/3 + 3 * ((2/3)^2 * (1 - ∑ i, p i * p i)) := by
  have h : ∑ i, p i * p i ≤ r := calc
    _ ≤ ∑ i, p i * r := sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (hm i) (hn i)
    _ = r := by rw [← sum_mul, hu, one_mul]
  linarith

/-- l = log₂ 3. g is message excess, j encoder randomness,
D disagreement per site on common erasures, u and v finite losses. -/
theorem budget {l g j s D u v : ℝ}
    (lo : 1 ≤ l) (hi : l ≤ 2) (hj : 0 ≤ j)
    (masks : (l - 1) * D + j ≤ g + u)
    (report : 1/3 ≤ s + j + 3*D + v) :
    (l - 1)/3 * (1/3 - s - v) ≤ g + u := by
  have h := mul_le_mul_of_nonneg_left report (sub_nonneg.mpr lo)
  nlinarith [mul_nonneg hj (sub_nonneg.mpr hi)]

#print axioms branchWeight
#print axioms modalCost
#print axioms budget
end SeedThreshold
