import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Normalized inequalities in scale.md. For actual runs, x is N plus movement,
u is the scaled number of packet incidences of a query, z its scaled charge
and cost the quantity being tested. All consumptions on one run share
the same inequality. The splicing and asymptotic premises are external.
-/
namespace QueryScale

open Finset
variable {I : Type}

/-- Short calls pay through incidence. Long calls pay through their own cost.
The split may vary with the path and with the call. -/
theorem price (calls : Finset I) (u z cost : I → ℝ)
    (N S C x a : ℝ)
    (hc : 0 ≤ C) (hx : 0 ≤ x) (ha : 1 ≤ a)
    (hu : ∀ i ∈ calls, 0 ≤ u i)
    (hw : ∀ i ∈ calls, 0 ≤ cost i)
    (base : N*S ≤ C*x + ∑ i ∈ calls, z i)
    (count : ∑ i ∈ calls, u i ≤ C*x)
    (split : ∀ i ∈ calls, z i ≤ a*u i ∨ z i ≤ C*a*cost i) :
    N*S ≤ C*a*(2*x + ∑ i ∈ calls, cost i) := by
  have nonneg : 0 ≤ a := by linarith
  have each (i : I) (hi : i ∈ calls) : z i ≤ a*u i + C*a*cost i := by
    rcases split i hi with h|h
    · exact le_add_of_le_of_nonneg h (mul_nonneg (mul_nonneg hc nonneg) (hw i hi))
    · exact le_add_of_nonneg_of_le (mul_nonneg nonneg (hu i hi)) h
  have tot := sum_le_sum each
  rw [sum_add_distrib, ← mul_sum, ← mul_sum] at tot
  have one := mul_le_mul_of_nonneg_right ha (mul_nonneg hc hx)
  have two := mul_le_mul_of_nonneg_left count nonneg
  linarith

/-- The power-law substitution: if h <= X^nu at short calls and
N*h <= X^nu*cost at long calls, this supplies the split used in price. -/
theorem power_split (C N a u h cost z : ℝ)
    (hc : 0 ≤ C) (hu : 0 ≤ u) (hh : 0 ≤ h)
    (cap : u ≤ C*N) (charge : z ≤ u*h)
    (regime : h ≤ a ∨ N*h ≤ a*cost) :
    z ≤ a*u ∨ z ≤ C*a*cost := by
  rcases regime with e|e
  · left
    exact charge.trans (by rw [mul_comm a u]; exact mul_le_mul_of_nonneg_left e hu)
  · right
    calc
      z ≤ u*h := charge
      _ ≤ C*N*h := mul_le_mul_of_nonneg_right cap hh
      _ ≤ C*a*cost := by
        rw [mul_assoc, mul_assoc]
        exact mul_le_mul_of_nonneg_left e hc

/-- A different split uses the literal length cap, for a comparison with
a given degree. B is the threshold (at least one), m the length. -/
theorem degree_split (C S a B u m z : ℝ) (d : ℕ)
    (hc : 0 ≤ C) (ha : 1 ≤ a)
    (hu : 0 ≤ u) (hm : 0 ≤ m)
    (choice : S ≤ a^(d+1))
    (incidence : z ≤ u*B) (bits : z ≤ C*S*m) :
    z ≤ a*u ∨ z ≤ C*a*(m*B^d) := by
  rcases le_total B a with e|e
  · left
    exact incidence.trans (by rw [mul_comm a u]; exact mul_le_mul_of_nonneg_left e hu)
  · right
    have pos : 0 ≤ a := by linarith
    have mono : a^d ≤ B^d := pow_le_pow_left₀ pos e d
    have e' : S ≤ a*B^d := by
      rw [pow_succ, mul_comm] at choice
      exact choice.trans (mul_le_mul_of_nonneg_left mono pos)
    calc
      z ≤ C*S*m := bits
      _ ≤ C*(a*B^d)*m := mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left e' hc) hm
      _ = C*a*(m*B^d) := by ring

#print axioms price
#print axioms power_split
#print axioms degree_split
end QueryScale
