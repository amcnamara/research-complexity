import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace History
open Finset

/-- Changes of probability on a fixed event under a stochastic matrix.
    The row probabilities of the event have oscillation at most d.
    P contains exactly the indices where the input change is positive. -/
theorem contract {X : Type} [Fintype X] (P : Finset X)
    (w r : X → ℝ) (b d : ℝ)
    (hw : ∑ i, w i = 0)
    (hp : ∀ i ∈ P, 0 ≤ w i) (hn : ∀ i ∉ P, w i ≤ 0)
    (hr : ∀ i, b ≤ r i) (hs : ∀ i, r i ≤ b+d) :
    ∑ i, w i * r i ≤ d * ∑ i ∈ P, w i := by
  classical
  have h (i : X) : w i * (r i - b) ≤ if i ∈ P then d * w i else 0 := by
    by_cases hi : i ∈ P
    · rw [if_pos hi, mul_comm d]
      exact mul_le_mul_of_nonneg_left (by linarith [hs i]) (hp i hi)
    · rw [if_neg hi]
      exact mul_nonpos_of_nonpos_of_nonneg (hn i hi) (sub_nonneg.mpr (hr i))
  calc
    _ = ∑ i, w i * (r i - b) := by
      simp only [mul_sub, sum_sub_distrib, ← sum_mul, hw, zero_mul, sub_zero]
    _ ≤ ∑ i, if i ∈ P then d * w i else 0 := sum_le_sum (fun i _ => h i)
    _ = _ := by rw [← sum_filter, mul_sum]; simp

/-- The two history channels are independent under each latent state.
    Subtracting their product of means leaves the centered product. -/
theorem center {X : Type} [Fintype X] (p f g : X → ℝ)
    (hp : ∑ i, p i = 1) (a b : ℝ)
    (hf : ∑ i, p i * f i = a) (hg : ∑ i, p i * g i = b) :
    (∑ i, p i * f i * g i) - a*b = ∑ i, p i * (f i - a) * (g i - b) := by
  calc
    _ = ∑ i, (p i * f i * g i - p i * f i * b - p i * g i * a + p i * (a*b)) := by
      rw [sum_add_distrib, sum_sub_distrib, sum_sub_distrib, ← sum_mul _ _ b,
        ← sum_mul _ _ a, ← sum_mul _ _ (a*b), hf, hg, hp]
      ring
    _ = _ := sum_congr rfl fun _ _ => by ring

#print axioms contract
#print axioms center
end History
