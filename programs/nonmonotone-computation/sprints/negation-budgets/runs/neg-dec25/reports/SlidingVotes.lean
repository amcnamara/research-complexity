import Mathlib.Order.Interval.Finset.Nat
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

namespace SlidingVotes
open Finset

/-- Index a window by its upper endpoint, including the clipped ends. -/
theorem window (n d w : Nat) (bound : w ≤ n) :
    (range (n + d)).filter (fun i => w ≤ i ∧ i < w + d) =
    Ico w (w + d) := by
  ext i
  simp only [mem_filter, mem_range, mem_Ico]
  omega

theorem right (n d w f : Nat) (bound : w ≤ n) (bit : f = 0 ∨ f = 1) :
    let yes := w + ((range (n + d)).filter (fun i => w ≤ i ∧ i < w + d)).card * f + (n-w)
    (f = 1 → 2 * yes = 2*n + d + d) ∧
    (f = 0 → 2 * yes + d = 2*n + d) := by
  dsimp
  rw [window n d w bound, Nat.card_Ico]
  rcases bit with rfl|rfl <;> simp <;> omega

/-- If each active data wire sees every position once, the sum of
    their loads over shifts is independent of the locations. -/
theorem spread {I J : Type*} [Fintype I] [Fintype J]
    (x : I → ℝ) (p : J → I ≃ I) :
    (∑ shift : I, ∑ j : J, x (p j shift)) =
      (Fintype.card J : ℝ) * ∑ i, x i := by
  rw [sum_comm]
  have h (j : J) : (∑ shift, x (p j shift)) = ∑ i, x i :=
    Equiv.sum_comp (p j) x
  simp_rw [h]
  simp

/-- The average corrected scores are uniformly approximated on both
    sides. The variation of the expected load is bounded on the band. -/
theorem margin {p q u v a b g : ℝ} (hg : 0 < g)
    (answers : g ≤ p - q) (load : v - u ≤ g/2)
    (yes : p + u - g/8 ≤ a) (no : b ≤ q + v + g/8) :
    0 < a - b := by
  linarith

#print axioms right
#print axioms spread
#print axioms margin
end SlidingVotes
