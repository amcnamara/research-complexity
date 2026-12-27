import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic

/-! Two finite inequalities for the binary Index mass argument.
I indexes a table mode and a Bob frequency. The mode probability is
absorbed symmetrically as a square root in h and v. No injectivity
of the Alice frequency map is assumed. -/
namespace BinaryRows
open Finset
variable {I R : Type*} [Fintype I] [DecidableEq R]

def charge (row : I → R) (h : I → ℝ) (r : R) : ℝ :=
  ∑ i, if row i = r then h i ^ 2 else 0

theorem grouped [Fintype R] (row : I → R) (h : I → ℝ) (u : R → ℝ) (v : I → ℝ) (B : ℝ)
    (hu : ∑ r, u r ^ 2 ≤ 1) (hv : ∑ i, v i ^ 2 ≤ 1)
    (hb : ∀ r, charge row h r ≤ B ^ 2) :
    (∑ i, u (row i) * h i * v i) ^ 2 ≤ B ^ 2 := by
  have grouping : (∑ i, (u (row i) * h i) ^ 2) = ∑ r, (u r) ^ 2 * charge row h r := by
    unfold charge
    simp_rw [Finset.mul_sum]
    rw [sum_comm (f := fun r i => u r ^ 2 * (if row i = r then h i ^ 2 else 0))]
    exact sum_congr rfl fun i _ => by simp [mul_pow]
  calc
    _ ≤ (∑ i, (u (row i) * h i) ^ 2) * ∑ i, v i ^ 2 :=
      Finset.sum_mul_sq_le_sq_mul_sq univ (fun i => u (row i) * h i) v
    _ ≤ ∑ i, (u (row i) * h i) ^ 2 := mul_le_of_le_one_right (by positivity) hv
    _ = ∑ r, u r ^ 2 * charge row h r := grouping
    _ ≤ ∑ r, u r ^ 2 * B ^ 2 :=
      sum_le_sum fun r _ => mul_le_mul_of_nonneg_left (hb r) (sq_nonneg _)
    _ ≤ B ^ 2 := by rw [← sum_mul]; exact mul_le_of_le_one_left (sq_nonneg _) hu

/-- For a shift of Bob frequencies, the possible target rows may
depend on the table mode. Sum over all those rows only once. -/
theorem shift (row : I → R) (h : I → ℝ) (r : R) (perm : Equiv.Perm I)
    (dest : Finset R) (B : ℝ)
    (goes : ∀ i, row i = r → row (perm i) ∈ dest)
    (budget : ∀ s ∈ dest, charge row h s ≤ B ^ 2) :
    charge row (fun i => h (perm i)) r ≤ (dest.card : ℝ) * B ^ 2 := by
  calc
    _ ≤ ∑ i, ∑ s ∈ dest, if row (perm i) = s then h (perm i) ^ 2 else 0 := by
      unfold charge
      refine sum_le_sum fun i _ => ?_
      by_cases hi : row i = r
      · simp [hi, goes i hi]
      · rw [if_neg hi]
        exact sum_nonneg fun s _ => by split <;> positivity
    _ = ∑ s ∈ dest, charge row h s := by
      rw [sum_comm]
      exact sum_congr rfl fun s _ =>
        Equiv.sum_comp perm (fun i => if row i = s then h i ^ 2 else 0)
    _ ≤ ∑ _s ∈ dest, B ^ 2 := sum_le_sum budget
    _ = (dest.card : ℝ) * B ^ 2 := by simp

#print axioms grouped
#print axioms shift
end BinaryRows
