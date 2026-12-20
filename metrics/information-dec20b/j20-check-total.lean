import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

open Finset
namespace ObserverReview

/-- A growing envelope controls the unnormalized product without
    dividing by the current expectation, which may have vanished. -/
theorem path (c d b m e : ℝ) (h : c ≤ b) (hb : 1 ≤ b) (hm : 1 ≤ m)
    (he : 0 ≤ e) (hd : d ≤ m*c) :
    d ≤ b * (if c+e < d then m else 1+e) ∧
    1 ≤ b * (if c+e < d then m else 1+e) := by
  split
  · constructor
    · nlinarith [mul_le_mul_of_nonneg_left h (show 0 ≤ m by linarith)]
    · nlinarith
  · constructor <;> nlinarith

/-- Expansion over prefixes of a stopped tree. Reference weights need
    only sum correctly within each ancestor; no conditional probabilities. -/
theorem ancestor {ι : Type*} (s : Finset ι) (q f : ι → ℝ)
    (p a : ℝ) (hm : ∑ i ∈ s, q i = p) (hq : ∀ i ∈ s, 0 ≤ q i)
    (hf : ∀ i ∈ s, a ≤ f i) :
    p*a ≤ ∑ i ∈ s, q i * f i := by
  rw [← hm, sum_mul]
  exact sum_le_sum (fun i hi => mul_le_mul_of_nonneg_left (hf i hi) (hq i hi))

/-- Conditional bound for the next envelope multiplier. -/
theorem multiplier (p s g u : ℝ) (hp : 0 ≤ p) (hs : p ≤ s)
    (hg : 0 ≤ g) (hu : 0 ≤ u) :
    (1-p)*g + p*u ≤ g+s*u := by
  linarith [mul_le_mul_of_nonneg_right hs hu, mul_nonneg hp hg]

#print axioms path
#print axioms ancestor
#print axioms multiplier
end ObserverReview
