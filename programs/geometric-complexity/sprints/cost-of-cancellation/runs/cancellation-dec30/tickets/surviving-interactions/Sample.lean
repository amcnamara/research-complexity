import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace SurvivingInteractions
open Finset

/-- Assign every row of a nonzero minor to only one column group.
The resulting matrix, zero outside the assigned groups, is still nonsingular. -/
theorem assignRows {ι J : Type} [Fintype ι] [DecidableEq ι]
    [Fintype J] [DecidableEq J] (A : Matrix ι ι ℝ)
    (group : ι → J) (h : A.det ≠ 0) :
    ∃ pick : ι → J, (Matrix.of fun i j => if pick i = group j then A i j else 0).det ≠ 0 := by
  let f : MultilinearMap ℝ (fun _ : ι => ι → ℝ) ℝ :=
    Matrix.detRowAlternating.toMultilinearMap
  let g : ι → J → ι → ℝ := fun i a j => if a = group j then A i j else 0
  have rows : (fun i => ∑ a, g i a) = (fun i j => A i j) := by
    funext i j
    simp [sum_apply, g]
  have expand := f.map_sum (α := fun _ => J) g
  rw [rows] at expand
  by_contra! bad
  apply h
  change f (fun i j => A i j) = 0
  rw [expand]
  exact sum_eq_zero fun i _ => bad i

/-- If a label hits the cut, the selector-left skip remains in the price
equation. Without the hit it cancels. Applied termwise, then summed. -/
theorem hitCorrection (b c d a x : ℝ) :
    (b*(1-a) + c*a) - (b*(1-(a+x)) + d*(a+x)) =
      (c-d)*a - (d-b)*x := by ring

/-- Charge expected bad labels in a batch of size at most s+1 to the
preceding half of the prefix. The v's are expected dimension drops. -/
theorem halfCharge (v : ℕ → ℝ) (s m : ℕ) (pos : 0 < s)
    (growth : m ≤ s+1) (drop : Antitone v) (nn : 0 ≤ v s) :
    (m : ℝ) * v s ≤ 3 * ∑ i ∈ Ico (s/2) s, v i := by
  have one : (∑ _i ∈ Ico (s/2) s, v s) ≤ ∑ i ∈ Ico (s/2) s, v i :=
    sum_le_sum fun i hi => drop (mem_Ico.mp hi).2.le
  rw [sum_const, nsmul_eq_mul, Nat.card_Ico] at one
  have b : (m : ℝ) ≤ 3 * ((s - s/2 : ℕ) : ℝ) := by
    exact_mod_cast (show m ≤ 3 * (s - s/2) by omega)
  exact (mul_le_mul_of_nonneg_right b nn).trans (by rw [mul_assoc]; linarith)

#print axioms assignRows
#print axioms hitCorrection
#print axioms halfCharge
end SurvivingInteractions
