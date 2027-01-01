import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace MidpointCharges
open Finset

variable {ι α : Type*} [Fintype ι] [Fintype α] [DecidableEq ι]

/-- Orthogonal rows, with arbitrary common square norm. This covers both
    the rotation and averaging over a uniform list of sign choices. -/
theorem square_budget (A : ι → α → ℝ) (w : ℝ)
    (orth : ∀ i j, ∑ a, A i a * A j a = if i = j then w else 0)
    (v : ι → ℝ) :
    ∑ a, (∑ i, v i * A i a)^2 = w * ∑ i, (v i)^2 := by
  calc
    _ = ∑ i, ∑ j, v i * v j * (∑ a, A i a * A j a) := by
      simp only [pow_two, sum_mul, mul_sum]
      rw [sum_comm]
      refine sum_congr rfl fun i _ => ?_
      rw [sum_comm]
      refine sum_congr rfl fun j _ => sum_congr rfl fun a _ => ?_
      ring
    _ = _ := by
      simp [orth, mul_ite, mul_sum, pow_two, mul_comm]

/-- The signed test array returns one coordinate after the change of basis. -/
theorem rotate (A : ι → α → ℝ)
    (orth : ∀ i j, ∑ a, A i a * A j a = if i = j then 1 else 0)
    (v : ι → ℝ) (j : ι) :
    ∑ a, (∑ i, v i * A i a) * A j a = v j := by
  simp only [sum_mul]
  rw [sum_comm]
  simp only [mul_assoc, ← mul_sum, orth]
  simp

omit [DecidableEq ι] in
/-- With the positive sign assigned to zero, each erroneous sign uses
    at least one unit of squared distance. -/
theorem wrong_signs (x y : ι → ℝ) (bits : ∀ i, x i = 1 ∨ x i = -1) :
    ((univ.filter (fun i => ¬ (x i = 1 ↔ 0 ≤ y i))).card : ℝ) ≤
      ∑ i, (x i - y i)^2 := by
  let P := fun i => ¬ (x i = 1 ↔ 0 ≤ y i)
  calc
    _ = ∑ _i ∈ univ.filter P, (1 : ℝ) := by simp [P]
    _ ≤ ∑ i ∈ univ.filter P, (x i - y i)^2 := by
      refine sum_le_sum fun i hi => ?_
      have h := (mem_filter.mp hi).2
      unfold P at h
      rcases bits i with hp | hn
      · have hy : y i < 0 := not_le.mp (fun h0 => h (iff_of_true hp h0))
        rw [hp]
        nlinarith
      · have hy : 0 ≤ y i := by
          by_contra h0
          exact h (iff_of_false (by linarith) h0)
        rw [hn]
        nlinarith
    _ ≤ _ := sum_le_sum_of_subset_of_nonneg (filter_subset P univ)
      (fun i _ _ => sq_nonneg _)

omit [DecidableEq ι] in
/-- A dependence excludes a prescribed sign pattern. Orient one
    coefficient negatively to make its contribution strictly positive. -/
theorem sign_obstruction (u v : ι → ℝ) (j : ι) (hj : u j < 0)
    (agree : ∀ i, 0 ≤ u i ↔ 0 ≤ v i) : 0 < ∑ i, u i * v i := by
  have same : ∀ i, u i < 0 ↔ v i < 0 := by
    intro i
    simpa only [not_le] using not_congr (agree i)
  refine sum_pos' (fun i _ => ?_) ⟨j, mem_univ _, mul_pos_of_neg_of_neg hj ((same j).mp hj)⟩
  rcases lt_or_ge (u i) 0 with h | h
  · exact (mul_pos_of_neg_of_neg h ((same i).mp h)).le
  · exact mul_nonneg h ((agree i).mp h)

/-- Restricting to the small-column factors leaves exactly two defects.
    The omitted actual payments are bounded, the pure terms can be large. -/
theorem defects (raw actual col : ι → ℝ) (small : Finset ι) :
    (∑ i, actual i * col i) -
      (∑ i ∈ small, (actual i - raw i) * col i) =
    (∑ i ∈ small, raw i * col i) + ∑ i ∈ smallᶜ, actual i * col i := by
  rw [← sum_add_sum_compl small (fun i => actual i * col i)]
  simp only [sub_mul, sum_sub_distrib]
  ring

/-- On three signs, averaging a pattern indicator with its opposite
    leaves only pair characters and the constant, after scaling. -/
theorem antipodes (x y z : ℝ) :
    (1+x)*(1+y)*(1+z) + (1-x)*(1-y)*(1-z) =
    2*(1+x*y+x*z+y*z) := by ring

#print axioms square_budget
#print axioms rotate
#print axioms wrong_signs
#print axioms sign_obstruction
#print axioms defects
#print axioms antipodes
end MidpointCharges
