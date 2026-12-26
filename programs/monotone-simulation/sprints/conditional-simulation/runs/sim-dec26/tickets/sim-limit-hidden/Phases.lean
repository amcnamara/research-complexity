import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace HiddenPhases
open Finset

/-- The count deviation event accepted in a phase stays inside its address. -/
theorem window (c p r a : ℝ)
    (hp : c+a ≤ p ∧ p ≤ c+3*a) (hr : |r-p| < a) :
    c < r ∧ r < c+4*a := by
  obtain ⟨l,u⟩ := abs_lt.mp hr
  constructor <;> linarith

/-- Difference of two averages when all other continuations agree. -/
theorem singlePhase (s : Finset ℕ) (j : ℕ) (hj : j ∈ s)
    (p y n : ℕ → ℝ) (agree : ∀ i ∈ s, i ≠ j → y i = n i) :
    (∑ i ∈ s, p i * y i) - (∑ i ∈ s, p i * n i) = p j * (y j - n j) := by
  rw [← sum_sub_distrib, sum_eq_single_of_mem j hj, mul_sub]
  intro i hi hij
  rw [agree i hi hij, sub_self]

/-- Conditional on selecting a phase, one uniform clip covers the weight. -/
theorem clipAverage (s : Finset ℕ) (j : ℕ) (hj : j ∈ s)
    (y n : ℕ → ℝ) (z : ℝ) (yes : y j = 1) (marked : n j = z)
    (agree : ∀ i ∈ s, i ≠ j → y i = n i) :
    (∑ i ∈ s, y i) - (∑ i ∈ s, n i) = 1-z := by
  simpa [yes, marked] using singlePhase s j hj (fun _ => 1) y n agree

/-- The addresses can have different probabilities. Keep the favorable
orientation and charge its main gap and its absolute discrepancy together. -/
theorem pair (F G a b c h d : ℝ) (ha : c ≤ a) (hb : c ≤ b)
    (hh : 0 ≤ h) (hf : a*(h+d) ≤ F) (hg : b*(h-d) ≤ G) :
    c*(h+|d|) ≤ max F 0 + max G 0 := by
  rcases le_total 0 d with hd|hd
  · rw [abs_of_nonneg hd]
    have w := mul_le_mul_of_nonneg_right ha (add_nonneg hh hd)
    linarith only [hf, w, le_max_left F 0, le_max_right G 0]
  · rw [abs_of_nonpos hd, ← sub_eq_add_neg]
    have w := mul_le_mul_of_nonneg_right hb (sub_nonneg.mpr (hd.trans hh))
    linarith only [hg, w, le_max_left G 0, le_max_right F 0]

/-- Any small tilt towards marker acceptance kills an ideal tie
despite separate implementation losses in the two populations. -/
theorem tilt (p y n a e : ℝ) (hy : y ≤ (1-a)*p + e)
    (hn : (1-a)*p + a - e ≤ n) (enough : 2*e ≤ a) :
    max (y - n) 0 = 0 := by
  exact max_eq_right (by linarith)

#print axioms window
#print axioms singlePhase
#print axioms clipAverage
#print axioms pair
#print axioms tilt
end HiddenPhases
