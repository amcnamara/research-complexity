import Mathlib.Algebra.Group.Equiv.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Two finite calculations used in the degree converse. The linear-algebra
part supplies the intersection cap, sign equality and sign pairing.
-/

namespace TailCollapse

open Finset

/-- A translate of an interpolation set meets the set of interest
in at least the expected number of points, in scaled form. -/
theorem translates {G : Type*} [AddGroup G] [Fintype G] [DecidableEq G]
    (points basis : Finset G) (R : ℕ)
    (cap : ∀ g, #(points.filter fun x => x + g ∈ basis) ≤ R) :
    #points * #basis ≤ Fintype.card G * R := by
  have rows (x : G) : ∑ g : G, (if x + g ∈ basis then 1 else 0 : ℕ) = #basis := by
    refine (Fintype.sum_equiv (Equiv.addLeft x)
      (fun g => if x + g ∈ basis then 1 else 0)
      (fun u => if u ∈ basis then 1 else 0) (fun _ => rfl)).trans ?_
    simp
  calc
    #points * #basis = ∑ _ ∈ points, #basis := by simp
    _ = ∑ x ∈ points, ∑ g : G, (if x + g ∈ basis then 1 else 0 : ℕ) :=
      sum_congr rfl fun x _ => (rows x).symm
    _ = ∑ g : G, #(points.filter fun x => x + g ∈ basis) := by
      rw [sum_comm]
      simp only [sum_boole, Nat.cast_id]
    _ ≤ ∑ _ : G, R := sum_le_sum fun g _ => cap g
    _ = _ := by simp

/-- The second moment of bias equals the number of pairs in a common
evaluation class times the number of polynomials, before normalization. -/
theorem second_moment {P X K : Type*} [Fintype P] [Fintype X] [DecidableEq K]
    (sgn : P → X → ℤ) (key : X → K)
    (agree : ∀ x y, key x = key y → ∀ p, sgn p x * sgn p y = 1)
    (flip : ∀ x y, key x ≠ key y → ∃ e : Equiv.Perm P,
      ∀ p, sgn (e p) x * sgn (e p) y = -(sgn p x * sgn p y)) :
    ∑ p, (∑ x, sgn p x) ^ 2 =
      (Fintype.card P : ℤ) * ∑ x, (#{y | key x = key y} : ℤ) := by
  have pair (x y : X) : ∑ p, sgn p x * sgn p y =
      (Fintype.card P : ℤ) * (if key x = key y then 1 else 0) := by
    by_cases h : key x = key y
    · simp [h, agree x y h]
    · obtain ⟨e, he⟩ := flip x y h
      have z := Fintype.sum_equiv e (fun p => -(sgn p x * sgn p y))
        (fun p => sgn p x * sgn p y) (fun p => (he p).symm)
      rw [sum_neg_distrib] at z
      rw [if_neg h, mul_zero]
      linarith
  simp_rw [pow_two, sum_mul_sum]
  rw [sum_comm, mul_sum]
  refine sum_congr rfl fun x _ => ?_
  rw [sum_comm]
  simp_rw [pair]
  rw [← mul_sum, sum_boole]

#print axioms translates
#print axioms second_moment

end TailCollapse
