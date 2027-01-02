import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Module
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Module
import Mathlib.Tactic.Ring

namespace LiteralBuffer
open Finset

/-- Moving one factor of a pair by a signed identification.
For spins, z is the signed third literal and y the signed new variable. -/
theorem third (x y z : ℝ) :
    1 - x*y + (x-y)*z = 1+x*(-y)+x*z+(-y)*z ∧
    1 - x*y - (x-y)*z = 1+x*(-y)+x*(-z)+(-y)*(-z) := by
  constructor <;> ring

theorem single (x y : ℝ) :
    1 - x*y + (x-y) = (1+x)*(1-y) ∧
    1 - x*y - (x-y) = (1-x)*(1+y) := by
  constructor <;> ring

variable {V ι : Type*} [AddCommGroup V] [Module ℝ V]

/-- If each signed deviation can be paid by one buffer, every real
combination is paid by its coefficient one-norm. -/
theorem absorb (C : V → Prop) (zero : C 0)
    (add : ∀ {x y}, C x → C y → C (x+y))
    (scale : ∀ {a : ℝ} {x}, 0 ≤ a → C x → C (a • x))
    (E : V) (δ : ι → V) (hp : ∀ i, C (E + δ i)) (hn : ∀ i, C (E - δ i))
    (I : Finset ι) (a : ι → ℝ) :
    C (((∑ i ∈ I, |a i|) • E) - ∑ i ∈ I, a i • δ i) := by
  have each (i : ι) : C (|a i| • E - a i • δ i) := by
    rcases le_total 0 (a i) with h | h
    · rw [abs_of_nonneg h, ← smul_sub]
      exact scale h (hn i)
    · rw [abs_of_nonpos h, show (-a i) • E - a i • δ i = (-a i) • (E + δ i) by module]
      exact scale (neg_nonneg.mpr h) (hp i)
  classical
  induction I using Finset.induction_on with
  | empty => simp only [sum_empty, zero_smul, sub_zero]
             exact zero
  | @insert i I hi ih =>
    rw [sum_insert hi, sum_insert hi, add_smul, add_sub_add_comm]
    exact add (each i) ih

#print axioms third
#print axioms single
#print axioms absorb
end LiteralBuffer
