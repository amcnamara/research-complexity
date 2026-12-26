import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic

/-! Directed endpoints with arbitrary proposals. The local charge must work
even for a distinguished vertex on a cycle or in an isolated component. -/

namespace PublicEndpoint
open Finset

variable {V : Type*} [DecidableEq V] (r : V) (s p : V → V)

def incoming (v : V) : ℤ := if s (p v) = v then 1 else 0
def outgoing (v : V) : ℤ := if p (s v) = v then 1 else 0

def charge (v : V) : ℤ :=
  (if v = r then 1 else 0) + incoming s p v - outgoing s p v

def required (v : V) : Prop :=
  if v = r then outgoing s p v = 0 ∨ incoming s p v ≠ 0
  else outgoing s p v = 0 ∨ incoming s p v = 0

theorem localCharge (v : V) :
    |charge r s p v| ≤ 2 ∧ (charge r s p v ≠ 0 → required r s p v) := by
  by_cases hv : v = r <;> by_cases hi : s (p v) = v <;>
    by_cases ho : p (s v) = v <;>
    norm_num [charge, required, incoming, outgoing, hi, ho, hv] at * <;>
    norm_num [hi, ho]

variable [Fintype V]

theorem cancellation : (∑ v, incoming s p v) = ∑ v, outgoing s p v := by
  let edge (v u : V) : ℤ := if s v = u ∧ p u = v then 1 else 0
  have hin (u : V) : (∑ v, edge v u) = incoming s p u := by
    rw [sum_eq_single (p u)]
    · simp [edge, incoming]
    · intro v _ hv
      simp [edge, Ne.symm hv]
    · simp
  have hout (v : V) : (∑ u, edge v u) = outgoing s p v := by
    rw [sum_eq_single (s v)]
    · simp [edge, outgoing]
    · intro u _ hu
      simp [edge, Ne.symm hu]
    · simp
  simp_rw [← hin, ← hout]
  exact sum_comm

theorem mass : (∑ v, charge r s p v) = 1 := by
  unfold charge
  rw [sum_sub_distrib, sum_add_distrib, cancellation, add_sub_cancel_right]
  simp

/-- Inputwise substitution of the cell selected by each vertex's
transcript. The transcript tree and its rectangle property are external. -/
theorem refine {L : Type*} [Fintype L] [DecidableEq L] (leaf : V → L)
    (value : V → L → ℤ) (h : ∀ v, value v (leaf v) = charge r s p v) :
    (∑ v, ∑ l, if l = leaf v then value v l else 0) = 1 := by
  simpa [h] using mass r s p

#print axioms localCharge
#print axioms cancellation
#print axioms mass
#print axioms refine

end PublicEndpoint
