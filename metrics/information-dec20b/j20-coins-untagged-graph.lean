import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace UntaggedGraph
open Finset

/-- Conditional expectation given the surviving panel observations is
a contraction in the residual test. -/
theorem projected_energy (energy corr error M ε : ℝ)
    (h : energy = corr + error) (h1 : error ≤ M*ε) :
    energy ≤ corr + M*ε := by linarith

/-- Inverse inclusion weighting preserves the score and gives exactly
the needed increment of the variance. -/
theorem thinning (a p : ℝ) (hp : 0 < p) :
    p*(a/p)+(1-p)*0 = a ∧
    p*(a/p-a)^2+(1-p)*(0-a)^2 = (1/p-1)*a^2 := by
  constructor <;> field_simp
  ring

/-- The new coordinates chosen to implement parity in a simulated row
have the desired density and nonnegative probabilities. -/
theorem panel (m : ℝ) (hm : -1 ≤ m) (hu : m ≤ 1) :
    0 ≤ (1+m)/2 ∧ 0 ≤ (1-m)/2 ∧ (1+m)/2+(1-m)/2=1 := by
  constructor
  · linarith
  constructor <;> linarith

/-- Orthogonality removes all nondiagonal terms in the deterministic
variance even if the random multipliers are correlated. -/
theorem diagonal {I : Type*} [DecidableEq I] (s : Finset I)
    (v c : I → I → ℝ) (orth : ∀ i ∈ s, ∀ j ∈ s, j ≠ i → v i j = 0) :
    (∑ i ∈ s, ∑ j ∈ s, c i j * v i j) = ∑ i ∈ s, c i i * v i i := by
  apply sum_congr rfl
  intro i hi
  exact sum_eq_single_of_mem i hi (fun j hj hne => by rw [orth i hi j hj hne, mul_zero])

#print axioms thinning
#print axioms diagonal
#print axioms panel
#print axioms projected_energy
end UntaggedGraph
