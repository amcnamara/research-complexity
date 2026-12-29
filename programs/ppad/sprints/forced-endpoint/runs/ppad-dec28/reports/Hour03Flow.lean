import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace Hour03Flow

open Finset
variable {X I : Type} [Fintype X] [Fintype I]

/-- The pairing may differ for every charged term. -/
theorem paired (f : X → ℤ) (flip : X → X)
    (inv : Function.Involutive flip) (neg : ∀ x, f (flip x) = - f x) :
    ∑ x, f x = 0 := by
  let p : Equiv X X := ⟨flip, flip, inv, inv⟩
  have h : ∑ x, f (flip x) = ∑ x, f x := Equiv.sum_comp p f
  simp_rw [neg, sum_neg_distrib] at h
  linarith

/-- Net is the count of correct sinks minus correct nonzero sources.
The graph identity and the pairing of each transcript are hypotheses.
All sums are for a fixed random seed on a finite input domain. -/
theorem excess (term : I → X → ℤ) (flip : I → X → X)
    (inv : ∀ i, Function.Involutive (flip i))
    (neg : ∀ i x, term i (flip i x) = - term i x)
    (net good : X → ℤ)
    (flow : ∀ x, ∑ i, term i x = 2 * net x - 1)
    (success : ∀ x, good x = 0 ∨ (good x = 1 ∧ net x = 1)) :
    2 * (∑ x, good x) ≤ (Fintype.card X : ℤ) +
      2 * (∑ x, max 0 (-net x)) := by
  have total : (∑ x, (2 * net x - 1)) = 0 := by
    simp_rw [← flow]
    rw [sum_comm]
    exact sum_eq_zero (fun i _ => paired (term i) (flip i) (inv i) (neg i))
  rw [sum_sub_distrib, ← mul_sum] at total
  have ones : (∑ _x : X, (1 : ℤ)) = (Fintype.card X : ℤ) := by simp
  rw [ones] at total
  have h : (∑ x, good x) ≤ ∑ x, (net x + max 0 (-net x)) := by
    refine sum_le_sum (fun x _ => ?_)
    rcases success x with h0 | ⟨h1, hn⟩
    · rw [h0]
      linarith [le_max_right (0 : ℤ) (-net x)]
    · rw [h1, hn]
      simp
  rw [sum_add_distrib] at h
  linarith

#print axioms paired
#print axioms excess
end Hour03Flow
