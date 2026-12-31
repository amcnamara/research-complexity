import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Restriction
open Finset

/-- The last term collects the pairs internal to the tail. -/
theorem word {I : Type*} (S : Finset I) (y c d : I → ℝ) (a u j x v P : ℝ) :
    (u-j-a*(x+v)) - (∑ i ∈ S, (y i+c i+a*d i)) - P =
    u - (a*x+j+∑ i ∈ S, y i) -
      (a*v+(∑ i ∈ S, c i)+a*(∑ i ∈ S, d i)+P) := by
  simp only [sum_add_distrib, mul_sum]
  ring

/-- With the extra pairs zero, the remaining free coordinates already
    parameterize the entire effective space. -/
theorem rightInverse {I J : Type*} (u a : ℝ) (z : I → ℝ) (q : J → ℝ) :
    (0-(-u)-a*(0+0), fun i => z i+0+a*0, fun j => q j) = (u,z,q) := by
  simp

theorem eliminate {I : Type*} [Fintype I] (weights gap : I → ℝ)
    (hc : ∀ i, 0 ≤ weights i) (hr : ∀ i, 0 ≤ gap i)
    (value : ∑ i, weights i * gap i = 0) (i : I) (hp : 0 < gap i) :
    weights i = 0 := by
  rcases (hc i).eq_or_lt with h|h
  · exact h.symm
  have ht : 0 < ∑ i, weights i * gap i :=
    sum_pos' (fun j _ => mul_nonneg (hc j) (hr j)) ⟨i,mem_univ i,mul_pos h hp⟩
  linarith

#print axioms word
#print axioms rightInverse
#print axioms eliminate
end Restriction
