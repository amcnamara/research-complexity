import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace TwoLevels
open Finset

-- The degree-two hit loss on a word of three literal indicators.
def three (x y z : ℝ) := 1 - x - y - z + x*y + x*z + y*z

-- Positive signed change. Reverse v and j for a negative change.
theorem redirect (i j v t b : ℝ) :
    t*i*(v-j) + b*(j*(1-v)+v*(1-j)) =
    t*three v (1-j) i + (b-t)*(j*(1-v)) + b*(v*(1-j)) := by
  unfold three
  ring

theorem diagonal (i v t b : ℝ) (hi : i*i = i) :
    t*i*(v-i) + b*(i*(1-v)+v*(1-i)) =
    (b-t)*(i*(1-v)) + b*(v*(1-i)) := by
  linear_combination -t * hi

-- Divide the desired residual by 1-lambda. Applies to both signs,
-- including zero choices in the second bank.
theorem room (a c p lam : ℝ) (ha : 0 < a) (hc : 2*a ≤ c)
    (hl : 0 ≤ lam) (mix : lam*c = a/2) (hp : 0 ≤ p) (ub : p ≤ c) :
    lam < 1 ∧ 0 ≤ a-lam*p ∧ a-lam*p ≤ (1-lam)*c := by
  have h : 0 < c := by linarith
  refine ⟨?_, ?_, ?_⟩
  · by_contra! bad
    nlinarith only [mix, ha, hc, mul_le_mul_of_nonneg_right bad h.le]
  · linarith only [mix, ha, mul_le_mul_of_nonneg_left ub hl]
  · linarith only [mix, ha, hc, mul_nonneg hl hp]

-- Signed sum left for the honest high corners.
theorem leftOver (a c k lam u n : ℝ) (ha : 0 ≤ a) (mix : lam*c = a/2)
    (rounded : k*u/2 ≤ n) :
    0 ≤ a*n - lam*(k*(c*(1+u)/2-c*(1-u)/2)) := by
  have h : lam*(k*(c*(1+u)/2-c*(1-u)/2)) = a*(k*u/2) := by
    linear_combination k*u * mix
  rw [h]
  exact sub_nonneg.mpr (mul_le_mul_of_nonneg_left rounded ha)

-- Number of copies in the two orientations.
theorem signs (k p : ℤ) : p - (k-p) = 2*p-k := by ring

-- Test only the active monomials of the selected cut.
theorem negative (s : Finset ℕ) (k : ℝ) (u n : ℕ → ℝ) (q : ℝ)
    (size : (s.card : ℝ) ≤ q) (rounded : ∀ i ∈ s, n i ≤ k*u i/2 + 2)
    (bad : k*(∑ i ∈ s, u i) < -4*q) : (∑ i ∈ s, n i) < 0 := by
  have h := sum_le_sum rounded
  simp only [sum_add_distrib, div_eq_mul_inv, ← sum_mul, ← mul_sum, sum_const, nsmul_eq_mul] at h
  linarith

#print axioms redirect
#print axioms diagonal
#print axioms room
#print axioms leftOver
#print axioms signs
#print axioms negative
end TwoLevels
