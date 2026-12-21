import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace QuantumShortLower

open Finset

/-- Entries of successive vectors up to the last site u of a path.
    The step only constrains the update where the site and its successor vanish. -/
theorem front (f : ℕ → ℕ → ℝ) (u : ℕ) (c : ℝ)
    (start : f 0 0 = 1) (vac : ∀ j, 0 < j → f 0 j = 0)
    (pad : ∀ n j, u < j → f n j = 0)
    (step : ∀ n j, j < u → f n (j+1) = 0 → f n (j+2) = 0 →
      f (n+1) (j+1) = c*f n j)
    (n : ℕ) (hn : n ≤ u) :
    (∀ j, n < j → f n j = 0) ∧ f n n = c^n := by
  induction n with
  | zero => exact ⟨vac, by rw [start, pow_zero]⟩
  | succ n ih =>
    obtain ⟨hz, hd⟩ := ih (by omega)
    constructor
    · intro j hj
      by_cases h : u < j
      · exact pad _ _ h
      cases j with
      | zero => omega
      | succ i =>
        rw [step n i (by omega) (hz _ (by omega)) (hz _ (by omega)),
          hz i (by omega), mul_zero]
    · rw [step n n (by omega) (hz _ (by omega)) (hz _ (by omega)),
        hd, pow_succ, mul_comm]

/-- Telescope the last-site loop perturbation between two symmetric evolutions.
    Before time 2u+1 neither side can reach the last site simultaneously. -/
theorem early (f g : ℕ → ℝ) (u n : ℕ) (c : ℝ) (hn : n < 2*u)
    (hf : ∀ i, i < u → f i = 0) (hg : ∀ i, i < u → g i = 0) :
    (∑ i ∈ range (n+1), c*f i*g (n-i)) = 0 := by
  apply sum_eq_zero
  intro i _
  by_cases hi : i < u
  · rw [hf i hi, mul_zero, zero_mul]
  · rw [hg (n-i) (by omega), mul_zero]

theorem hit (f g : ℕ → ℝ) (u : ℕ) (c : ℝ)
    (hf : ∀ i, i < u → f i = 0) (hg : ∀ i, i < u → g i = 0)
    (hf' : f u = c^u) (hg' : g u = c^u) :
    (∑ i ∈ range (2*u+1), c*f i*g (2*u-i)) = c^(2*u+1) := by
  rw [sum_eq_single u]
  · rw [show 2*u-u = u by omega, hf', hg', pow_succ, two_mul, pow_add]
    ring
  · intro i hmem hi
    have := mem_range.mp hmem
    by_cases h : i < u
    · rw [hf i h, mul_zero, zero_mul]
    · rw [hg (2*u-i) (by omega), mul_zero]
  · intro h
    exact False.elim (h (mem_range.mpr (by omega)))

theorem amplify (a b t : ℝ) (ha : a ≤ 1/128) (hb : b ≤ 1/64)
    (ht : 1 - 2*(a+b) ≤ t) : 61/64 ≤ t := by
  linarith

#print axioms front
#print axioms early
#print axioms hit
#print axioms amplify
end QuantumShortLower
