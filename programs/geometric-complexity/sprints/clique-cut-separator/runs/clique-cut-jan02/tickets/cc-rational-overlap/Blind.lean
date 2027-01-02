import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace OverlapBlind

/-- One fresh sign keeps a contraction of the selected magnitude. -/
theorem fresh (a b : ℝ) : |a| ≤ |a-b| ∨ |a| ≤ |a+b| := by
  have h := abs_add_le (a-b) (a+b)
  rw [show a-b+(a+b) = 2*a by ring, abs_mul, abs_of_pos (by norm_num : (0:ℝ) < 2)] at h
  by_contra! e
  linarith

/-- Multiplicative decrease of the conditional potential when at least one
    of the two next signs succeeds. -/
theorem decay (p x y : ℝ) (a : x ≤ p) (b : y ≤ p)
    (one : x ≤ p/2 ∨ y ≤ p/2) : (x+y)/2 ≤ (3/4)*p := by
  rcases one with h | h <;> linarith

/-- Deleting light fibers decreases density by at most their cutoff. -/
theorem density (d f t : ℝ) (h : d ≤ f + (1-f)*t)
    (hf : 0 ≤ f) (ht : 0 ≤ t) : d-t ≤ f := by nlinarith

/-- Each Lagrange factor for a separated fiber. -/
theorem factor (a b t h : ℝ) (ht : |a| ≤ t) (hb : h ≤ |b|) (hh : 0 < h) :
    |a / b| ≤ t / h := by
  rw [abs_div]
  exact div_le_div₀ (le_trans (abs_nonneg a) ht) ht hh hb

/-- A sufficiently small perturbation preserves the whole trichotomy
    at any nonzero probe value. -/
theorem stable (u v : ℝ) (h : |v-u| < |u|) :
    (0 < u ∧ 0 < v) ∨ (u < 0 ∧ v < 0) := by
  rcases le_or_gt 0 u with pos | neg
  · rw [abs_of_nonneg pos] at h
    left
    constructor <;> linarith [(abs_lt.mp h).1, abs_nonneg (v-u)]
  · rw [abs_of_neg neg] at h
    right
    exact ⟨neg, by linarith [(abs_lt.mp h).2]⟩

#print axioms fresh
#print axioms decay
#print axioms density
#print axioms factor
#print axioms stable
end OverlapBlind
