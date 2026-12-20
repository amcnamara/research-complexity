import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset

/-! Exact support repair. We use a separate conditional distribution on maps
for each input. The observation is generated independently given the input. -/
namespace ConversionReview
open Finset
variable {X Y Z : Type*} [Fintype X] [Fintype Y] [Fintype Z]
  [DecidableEq Y]

theorem rejected (A : X → Y → ℝ) (B : X → Z → ℝ)
    (m : X → (Y → Z) → ℝ) (a : ℝ)
    (ha : ∀ x y, 0 ≤ A x y) (floorA : ∀ x y, 0 < A x y → a ≤ A x y)
    (hm : ∀ x f, 0 ≤ m x f) :
    let bad := fun (x : X) (f : Y → Z) => ∃ y, 0 < A x y ∧ B x (f y) = 0
    a * (∑ x, ∑ f, if bad x f then m x f else 0) ≤
      ∑ x, ∑ f, m x f * ∑ y, if B x (f y) = 0 then A x y else 0 := by
  intro bad
  rw [mul_sum]
  refine sum_le_sum fun x _ => ?_
  rw [mul_sum]
  refine sum_le_sum fun f _ => ?_
  have h (y : Y) : 0 ≤ if B x (f y) = 0 then A x y else 0 := by
    split
    · exact ha _ _
    · exact le_rfl
  split
  · rename_i fail
    obtain ⟨y,hy,hz⟩ := fail
    have bound := single_le_sum (s := univ)
      (f := fun y => if B x (f y) = 0 then A x y else 0)
      (fun i _ => h i) (mem_univ y)
    simp only [if_pos hz] at bound
    rw [mul_comm a]
    exact mul_le_mul_of_nonneg_left ((floorA x y hy).trans bound) (hm x f)
  · rw [mul_zero]
    exact mul_nonneg (hm x f) (sum_nonneg fun i _ => h i)

#print axioms rejected
end ConversionReview
