import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PoolTrace
open Finset

-- A designated triple present in the mask contributes at least one.
theorem three (j : ℝ) (h : 3 ≤ j) : 2 ≤ (j-1)*(j-2) := by
  nlinarith

-- A conditional lower bound in every active component survives averaging.
theorem average (I : Finset ℕ) (w L : ℕ → ℝ) (gap mass : ℝ)
    (hn : ∀ i ∈ I, 0 ≤ w i) (hm : ∑ i ∈ I, w i = mass)
    (h : ∀ i ∈ I, 0 < w i → gap ≤ L i) :
    mass*gap ≤ ∑ i ∈ I, w i*L i := by
  rw [← hm, sum_mul]
  apply sum_le_sum
  intro i hi
  rcases (hn i hi).eq_or_lt with e | hp
  · simp [← e]
  exact mul_le_mul_of_nonneg_left (h i hi hp) hp.le

-- An aggregate pair error e in each entry gives at most 2*k^2*e error
-- on a fixed cut. H is the signed singleton error and Z the pair error.
theorem reserve (k e base H Z : ℝ) (hk : 0 ≤ k) (he : 0 ≤ e)
    (hh : H ≤ k^2*e) (hz : -(k^2*e) ≤ Z) (hb : 4*k^2*e ≤ base) :
    0 ≤ base-H+Z := by
  have hv := mul_nonneg (mul_nonneg hk hk) he
  linarith

-- Each other coordinate and its complement together pay the original singleton.
theorem rows (m h z : ℝ) :
    (z+(h-z) = h) ∧ ((m-h-z)+z = m-h) := by
  constructor <;> ring

-- The four readings of one pair of bits and their complements.
theorem four (m a b z : ℝ) : z+(a-z)+(b-z)+(m-a-b+z) = m := by ring

-- Homogeneous loss survives clearing denominators on all trace coordinates.
theorem loss (m H Z k : ℝ) (hk : 0 < k) :
    k*m-k*H+k*Z < 0 ↔ m-H+Z < 0 := by
  rw [← mul_sub, ← mul_add]
  constructor
  · intro h
    by_contra! hn
    exact (not_lt_of_ge (mul_nonneg hk.le hn)) h
  · exact fun h => mul_neg_of_pos_of_neg hk h

#print axioms three
#print axioms average
#print axioms reserve
#print axioms rows
#print axioms four
#print axioms loss
end PoolTrace
