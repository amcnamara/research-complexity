import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Each slot is one physical input to a maximum. Sums have already
   been collected into linear coefficients for the raw prices and
   earlier maximum wires. -/
namespace ApexSigns

open Finset

variable {I J : Type*} [Fintype I] [Fintype J]

theorem transpose_sum (a : I → ℝ) (N : I → J → ℝ) (v : J → ℝ) :
    (∑ i, a i * ∑ j, N i j * v j) = ∑ j, (∑ i, a i * N i j) * v j := by
  simp only [Finset.mul_sum, Finset.sum_mul, mul_assoc]
  rw [sum_comm]

/-- The incidence row L i is the unit vector at the parent maximum.
    N i gives the input slot's uses of earlier maxima. -/
theorem net (a r : I → ℝ) (L N : I → J → ℝ) (v d : J → ℝ) (b : ℝ)
    (balance : ∀ j, ∑ i, a i * L i j = d j + ∑ i, a i * N i j) :
    (∑ i, a i * ((∑ j, L i j * v j) - (r i + ∑ j, N i j * v j))) =
      (b + ∑ j, d j * v j) - (b + ∑ i, a i * r i) := by
  simp only [mul_sub, mul_add, sum_sub_distrib, sum_add_distrib]
  rw [transpose_sum a L, transpose_sum a N]
  simp_rw [balance, add_mul, sum_add_distrib]
  ring

/-- On a common negative mask all negative terms vanish throughout
    the cross rectangle. A nonpositive sum is then zero. -/
theorem negative (a s : I → ℝ) (len z : ℝ)
    (slack : ∀ i, 0 ≤ s i) (tight : ∀ i, a i < 0 → s i = 0)
    (pos : 0 < len) (cross : ∑ i, a i*s i = -len*z^2) : z = 0 := by
  have h : 0 ≤ ∑ i, a i*s i := by
    apply sum_nonneg
    intro i _
    rcases lt_or_ge (a i) 0 with l|r
    · rw [tight i l, mul_zero]
    · exact mul_nonneg r (slack i)
  by_contra ne
  linarith [mul_pos pos (sq_pos_of_ne_zero ne)]

/-- On a common positive mask the opposite terms form a nonnegative
    factorization indexed only by the original physical slots. -/
theorem positive (a s : I → ℝ) (len z : ℝ)
    (tight : ∀ i, 0 < a i → s i = 0)
    (cross : ∑ i, a i*s i = -len*z^2) :
    ∑ i, max (-a i) 0 * s i = len*z^2 := by
  calc
    _ = ∑ i, -(a i*s i) := by
      apply sum_congr rfl
      intro i _
      rcases le_or_gt (a i) 0 with l|r
      · rw [max_eq_left (neg_nonneg.mpr l), neg_mul]
      · simp [tight i r]
    _ = _ := by rw [sum_neg_distrib, cross]; ring

omit [Fintype I] in
/-- It suffices to have a common superset of the signed support.
    Each column can come from a different original row. -/
theorem common_mask {α β : Type*} (a : β → I → ℝ) (s : α → I → ℝ)
    (M : Set I) (register : ∀ x i, a x i < 0 → i ∈ M)
    (available : ∀ y i, i ∈ M → s y i = 0) :
    ∀ x y i, a x i < 0 → s y i = 0 :=
  fun x y i hi => available y i (register x i hi)

#print axioms transpose_sum
#print axioms net
#print axioms negative
#print axioms positive
#print axioms common_mask
end ApexSigns
