import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Ring

/- The analytic count (14) in average.md and the use of a common mask. -/
namespace BalancedQueries
open Finset
noncomputable section

/-- In coordinates, energy i l is the squared norm of the projection of
    the transformed basis vector i for map l. -/
theorem census {I L : Type} [Fintype I] [Fintype L]
    (energy : I → L → ℝ) (constraints : L → ℕ) (mass : ℝ)
    (balanced : ∀ i, ∑ l, energy i l = mass)
    (rank : ∀ l, ∑ i, energy i l ≤ (constraints l : ℝ)) :
    (Fintype.card I : ℝ) * mass ≤ ∑ l, (constraints l : ℝ) := by
  calc
    _ = ∑ i : I, ∑ l, energy i l := by simp [balanced]
    _ = ∑ l, ∑ i, energy i l := sum_comm
    _ ≤ _ := sum_le_sum (fun l _ => rank l)

/-- Combining orthogonal sign columns with a transitive list of shifts.
    The result gives a scaled multiple of the identity for every matrix. -/
theorem conjugate {I A : Type} [Fintype I] [Fintype A] [DecidableEq I]
    (p : I → Equiv.Perm I) (trans : ∀ i, Function.Bijective (fun r => p r i))
    (sign : A → I → ℝ)
    (orth : ∀ i j, (∑ a, sign a i * sign a j) =
      if i = j then (Fintype.card A : ℝ) else 0)
    (X : I → I → ℝ) (i j : I) :
    (∑ r, ∑ a, sign a i * sign a j * X (p r i) (p r j)) =
      if i = j then (Fintype.card A : ℝ) * ∑ k, X k k else 0 := by
  simp_rw [← sum_mul, orth]
  by_cases h : i = j
  · subst j
    simp only [if_true, ← mul_sum]
    exact congrArg (fun y => (Fintype.card A : ℝ) * y)
      (Equiv.ofBijective (fun r => p r i) (trans i) |>.sum_comp (fun k => X k k))
  · simp [h]

/-- Each transformed query is bijective as a function of one common mask.
    The list cost may depend arbitrarily on the input. -/
theorem commonMask {S L : Type} [Fintype S] [Fintype L]
    (transform : L → Equiv.Perm S) (cost : S → ℕ) :
    (∑ mask, ∑ l, cost (transform l mask)) =
      Fintype.card L * ∑ x, cost x := by
  rw [sum_comm]
  simp [Equiv.sum_comp]

#print axioms census
#print axioms conjugate
#print axioms commonMask
end
end BalancedQueries
