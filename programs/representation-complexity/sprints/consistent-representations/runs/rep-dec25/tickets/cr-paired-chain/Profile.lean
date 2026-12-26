import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Coefficient extraction by grouping swaps. -/
namespace Profile
open Finset

/-- A strictly positive weighted sum of numbers of one sign can vanish
only if every entry is zero. -/
theorem vanish {I : Type} [Fintype I] (a w : I → ℝ)
    (hw : ∀ i, 0 < w i) (hs : (∀ i, 0 ≤ a i) ∨ ∀ i, a i ≤ 0)
    (hz : ∑ i, w i * a i = 0) (j : I) : a j = 0 := by
  rcases hs with pos|neg
  · have h := single_le_sum (f := fun i => w i*a i)
      (fun i _ => mul_nonneg (hw i).le (pos i)) (mem_univ j)
    rw [hz] at h
    exact le_antisymm (le_of_mul_le_mul_left (by simpa using h : w j*a j ≤ w j*0) (hw j)) (pos j)
  · have h := single_le_sum (f := fun i => -(w i*a i))
      (fun i _ => neg_nonneg.mpr (mul_nonpos_of_nonneg_of_nonpos (hw i).le (neg i))) (mem_univ j)
    rw [sum_neg_distrib, hz] at h
    exact le_antisymm (neg j) (le_of_mul_le_mul_left (by simpa using h : w j*0 ≤ w j*a j) (hw j))

/-- The sum over ordered pairs is split into classes of identical
monomials. Each class sum agrees with that of the identity matrix. -/
theorem transfer {I J : Type} [Fintype I] [Fintype J] [DecidableEq I] [DecidableEq J]
    (key : I → I → J) (g : I → I → ℝ) (x : I → ℝ) (w : J → ℝ)
    (mono : ∀ i j, x i*x j = w (key i j))
    (matchSum : ∀ b, (∑ i, ∑ j, if key i j = b then g i j else 0) =
        ∑ i, if key i i = b then (1 : ℝ) else 0) :
    (∑ i, ∑ j, g i j*(x i*x j)) = ∑ i, (x i)^2 := by
  calc
    _ = ∑ b, (∑ i, ∑ j, if key i j = b then g i j else 0)*w b := by
      simp only [sum_mul]
      rw [sum_comm (s := (univ : Finset J))]
      apply sum_congr rfl
      intro i _
      rw [sum_comm (s := (univ : Finset J))]
      simp [ite_mul, mono]
    _ = ∑ b, (∑ i, if key i i = b then (1 : ℝ) else 0)*w b := by simp only [matchSum]
    _ = _ := by
      simp only [sum_mul]
      rw [sum_comm]
      simp [ite_mul, sq, mono]

/-- Unnormalized vectors on paths 00, 01, 10, 11 of the fixed link. -/
theorem control (a b c d : ℝ) :
    (a*c+b*d)^2 + (a*d-b*c)^2 + (b*d)^2 =
    a^2*c^2 + a^2*d^2 + b^2*c^2 + 2*b^2*d^2 := by ring

#print axioms vanish
#print axioms transfer
#print axioms control
end Profile
