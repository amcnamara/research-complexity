import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace RationalRotation
open Finset

/-- A real factorization in three directions. -/
theorem triangle (x y u v s : ℝ) (hs : s^2 = 3) :
    ((1+x)*(1+u) + (1-x/2+s*y/2)*(1-u/2+s*v/2)
      + (1-x/2-s*y/2)*(1-u/2-s*v/2))/3 = 1 + (x*u+y*v)/2 := by
  calc
    _ = 1 + x*u/2 + s^2*y*v/6 := by ring
    _ = _ := by rw [hs]; ring

/-- The squared characteristic function of a finite law is expressed
    using the real part of its two-sample phase ratio. -/
theorem contract {ι : Type*} [DecidableEq ι] (I : Finset ι) (p : ι → ℝ)
    (M d : ℝ) (R : ι → ι → ℝ) (hd : 0 ≤ d)
    (hp : ∀ i ∈ I, 0 ≤ p i) (hm : ∀ i ∈ I, p i ≤ M)
    (norm : ∑ i ∈ I, p i = 1)
    (diag : ∀ i ∈ I, R i i = 1)
    (gap : ∀ i ∈ I, ∀ j ∈ I, j ≠ i → R i j ≤ 1-d) :
    ∑ i ∈ I, p i * (∑ j ∈ I, p j * R i j) ≤ 1-d*(1-M) := by
  have row (i) (hi : i ∈ I) : ∑ j ∈ I, p j * R i j ≤ 1-d*(1-M) := by
    calc
      _ ≤ ∑ j ∈ I, (p j * (1-d) + if j=i then p i*d else 0) := by
        apply sum_le_sum
        intro j hj
        by_cases h : j = i
        · subst j
          rw [if_pos rfl, diag i hi]
          exact le_of_eq (by ring)
        · rw [if_neg h, add_zero]
          exact mul_le_mul_of_nonneg_left (gap i hi j hj h) (hp j hj)
      _ = 1-d + p i*d := by
        rw [sum_add_distrib, ← sum_mul, norm, one_mul]
        simp [hi]
      _ ≤ _ := by nlinarith [hm i hi]
  calc
    _ ≤ ∑ i ∈ I, p i * (1-d*(1-M)) := by
      exact sum_le_sum fun i hi => mul_le_mul_of_nonneg_left (row i hi) (hp i hi)
    _ = _ := by rw [← sum_mul, norm, one_mul]

/-- Every list missing one count leaves at least the mass of one word. -/
theorem listMiss (n hits : ℕ) (h : hits < 2^n) :
    1 ≤ 2^n - hits := Nat.sub_pos_of_lt h

#print axioms triangle
#print axioms contract
#print axioms listMiss
end RationalRotation
