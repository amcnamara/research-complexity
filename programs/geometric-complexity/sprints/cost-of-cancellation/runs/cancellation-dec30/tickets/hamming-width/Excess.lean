import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Counting certificates after restriction to a face. -/

namespace HammingExcess

open Finset

/-- At a matched leaf the surprisal z is the log of the mass ratio
between the process with fixed coordinates and the original process. -/
theorem leaf (a b z : ℝ) (ha : 0 ≤ a) (hb : a * Real.exp z = b) :
    a * z ≤ b * Real.exp (-1) := by
  rw [← hb, mul_assoc, ← Real.exp_add]
  apply mul_le_mul_of_nonneg_left _ ha
  have h := Real.add_one_le_exp (z + -1)
  linarith

variable {X I J : Type} [Fintype X] [Fintype I] [Fintype J]

/-- If a coordinate is covered at least q times, its nonnegative
surprisal contributes at least q times to the total over positions. -/
theorem coverage (q : ℝ) (w : I → ℝ) (use : J → I → ℝ)
    (hw : ∀ i, 0 ≤ w i) (hit : ∀ i, q ≤ ∑ j, use j i) :
    q * ∑ i, w i ≤ ∑ j, ∑ i, use j i * w i := by
  rw [mul_sum, sum_comm (f := fun j i => use j i * w i)]
  refine sum_le_sum (fun i _ => ?_)
  rw [← sum_mul]
  exact mul_le_mul_of_nonneg_right (hit i) (hw i)

/-- The final bound in natural logarithms. At an unmatched leaf both
its charge and its forced mass are zero. The mass hypothesis is the
subprobability bound proved by the prefix tree in the note. -/
theorem count (a : X → ℝ) (b z : X → J → ℝ) (q h : ℝ)
    (ha : ∀ x, 0 ≤ a x) (law : ∑ x, a x = 1)
    (cover : ∀ x, q * h ≤ ∑ j, z x j)
    (step : ∀ x j, (z x j = 0 ∧ b x j = 0) ∨ a x * Real.exp (z x j) = b x j)
    (mass : ∀ j, ∑ x, b x j ≤ 1) :
    q * h ≤ (Fintype.card J : ℝ) * Real.exp (-1) := by
  calc
    _ = ∑ x, a x * (q * h) := by rw [← sum_mul, law, one_mul]
    _ ≤ ∑ x, a x * ∑ j, z x j := by
      exact sum_le_sum fun x _ => mul_le_mul_of_nonneg_left (cover x) (ha x)
    _ = ∑ j, ∑ x, a x * z x j := by simp_rw [mul_sum]; rw [sum_comm]
    _ ≤ ∑ _j : J, Real.exp (-1) := by
      refine sum_le_sum (fun j _ => ?_)
      calc
        _ ≤ ∑ x, b x j * Real.exp (-1) := by
          refine sum_le_sum (fun x _ => ?_)
          rcases step x j with ⟨hz, hb⟩ | hstep
          · simp [hz, hb]
          · exact leaf _ _ _ (ha x) hstep
        _ ≤ _ := by
          rw [← sum_mul]
          exact mul_le_of_le_one_left (Real.exp_pos _).le (mass j)
    _ = _ := by simp

#print axioms leaf
#print axioms coverage
#print axioms count

end HammingExcess
