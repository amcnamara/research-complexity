import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
The mixed estimate in (6) and its use in (11) for two exterior factors.
x,y include the common exponential loss L. The quiet hypothesis comes
from the distance between the baseline means and the clipping thresholds.
-/
namespace ExteriorInteraction
open Finset

theorem mixed {g a b c x y : ℝ} (hx : 0 ≤ x) (hy : 0 ≤ y)
    (da : |a-g| ≤ x) (db : |b-g| ≤ y)
    (ca : |c-b| ≤ x) (cb : |c-a| ≤ y)
    (quiet : x+y < 1/4 → a = g ∧ b = g ∧ c = g) :
    |c-a-b+g| ≤ 16*x*y := by
  by_cases h : x+y < 1/4
  · obtain ⟨rfl,rfl,rfl⟩ := quiet h
    simp only [sub_self, zero_sub, neg_add_cancel, abs_zero]
    exact mul_nonneg (mul_nonneg (by norm_num) hx) hy
  rcases le_total x y with hxy | hyx
  · calc
      _ = |(c-b)-(a-g)| := by congr 1; ring
      _ ≤ |c-b| + |a-g| := abs_sub _ _
      _ ≤ x+x := add_le_add ca da
      _ ≤ _ := by nlinarith [mul_le_mul_of_nonneg_left (show 1/8 ≤ y by linarith) hx]
  · calc
      _ = |(c-a)-(b-g)| := by congr 1; ring
      _ ≤ |c-a| + |b-g| := abs_sub _ _
      _ ≤ y+y := add_le_add cb db
      _ ≤ _ := by nlinarith [mul_le_mul_of_nonneg_left (show 1/8 ≤ x by linarith) hy]

/-- M contains both ordinary coefficients, the hard cutoff and the unrounded
moment. Rows and columns vanish because the omitted factor is exterior. -/
theorem exterior {I J : Type*} (s : Finset I) (t : Finset J)
    (M : I → J → ℝ) (row : ∀ i ∈ s, ∑ j ∈ t, M i j = 0)
    (col : ∀ j ∈ t, ∑ i ∈ s, M i j = 0)
    (g : ℝ) (a : I → ℝ) (b : J → ℝ) (c : I → J → ℝ)
    {x y : ℝ} (hx : 0 ≤ x) (hy : 0 ≤ y)
    (da : ∀ i ∈ s, |a i - g| ≤ x) (db : ∀ j ∈ t, |b j - g| ≤ y)
    (ca : ∀ i ∈ s, ∀ j ∈ t, |c i j - b j| ≤ x)
    (cb : ∀ i ∈ s, ∀ j ∈ t, |c i j - a i| ≤ y)
    (quiet : x+y < 1/4 → ∀ i ∈ s, ∀ j ∈ t, a i = g ∧ b j = g ∧ c i j = g) :
    |∑ i ∈ s, ∑ j ∈ t, c i j * M i j| ≤
      16*x*y * ∑ i ∈ s, ∑ j ∈ t, |M i j| := by
  have r (f : I → ℝ) : (∑ i ∈ s, ∑ j ∈ t, f i * M i j) = 0 := by
    refine sum_eq_zero fun i hi => ?_
    rw [← mul_sum, row i hi, mul_zero]
  have h : (∑ i ∈ s, ∑ j ∈ t, b j * M i j) = 0 := by
    rw [sum_comm]
    refine sum_eq_zero fun j hj => ?_
    rw [← mul_sum, col j hj, mul_zero]
  have eq : (∑ i ∈ s, ∑ j ∈ t, c i j * M i j) =
      ∑ i ∈ s, ∑ j ∈ t, (c i j - a i - b j + g) * M i j := by
    simp only [add_mul, sub_mul, sum_add_distrib, sum_sub_distrib]
    rw [r a, h, r (fun _ => g), sub_zero, sub_zero, add_zero]
  rw [eq, mul_sum]
  apply (abs_sum_le_sum_abs _ _).trans
  refine sum_le_sum fun i hi => ?_
  rw [mul_sum]
  apply (abs_sum_le_sum_abs _ _).trans
  refine sum_le_sum fun j hj => ?_
  rw [abs_mul]
  exact mul_le_mul_of_nonneg_right
    (mixed hx hy (da i hi) (db j hj) (ca i hi j hj) (cb i hi j hj)
      (fun small => quiet small i hi j hj)) (abs_nonneg _)

#print axioms mixed
#print axioms exterior
end ExteriorInteraction
