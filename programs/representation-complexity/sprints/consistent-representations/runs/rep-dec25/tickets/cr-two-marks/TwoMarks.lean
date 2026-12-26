import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Finite form of the product estimate in rectangles.md (3).
The two majorants are fixed across the opposite coordinate.
The hypotheses are just the inequalities for the two families of sections. -/
namespace TwoMarks
open Finset

variable {X Y : Type*}

theorem corner {a c : ℝ} (ha' : a ≤ 1)
    (hc' : c ≤ 1) :
    2 * ((1+a)/2 * ((1+c)/2)) - 1 ≤ a*c := by
  nlinarith [mul_nonneg (sub_nonneg.mpr ha') (sub_nonneg.mpr hc')]

/-- s is the threshold indicator, f and g indicate the desired parities.
    The inequality even allows fractional s and weighted indicators. -/
theorem joint (I : Finset X) (J : Finset Y) (s : X → Y → ℝ)
    (f a : X → ℝ) (g c : Y → ℝ)
    (hs : ∀ i ∈ I, ∀ j ∈ J, 0 ≤ s i j ∧ s i j ≤ 1)
    (ha : ∀ i ∈ I, 0 ≤ a i ∧ a i ≤ 1)
    (hc : ∀ j ∈ J, 0 ≤ c j ∧ c j ≤ 1)
    (hg : ∀ j ∈ J, 0 ≤ g j)
    (hx : ∀ j ∈ J, (∑ i ∈ I, s i j * f i) ≤ ∑ i ∈ I, s i j * ((1+a i)/2))
    (hy : ∀ i ∈ I, (∑ j ∈ J, s i j * g j) ≤ ∑ j ∈ J, s i j * ((1+c j)/2)) :
    (∑ i ∈ I, ∑ j ∈ J, s i j * (2 * (f i * g j) - 1)) ≤
    (∑ i ∈ I, a i) * (∑ j ∈ J, c j) := by
  let u : X → ℝ := fun i => (1+a i)/2
  let v : Y → ℝ := fun j => (1+c j)/2
  have left : (∑ i ∈ I, ∑ j ∈ J, s i j * (f i * g j)) ≤
      ∑ i ∈ I, ∑ j ∈ J, s i j * (u i * g j) := by
    rw [sum_comm, sum_comm (s := I)]
    apply sum_le_sum
    intro j hj
    simp only [← mul_assoc, ← sum_mul]
    exact mul_le_mul_of_nonneg_right (hx j hj) (hg j hj)
  have right : (∑ i ∈ I, ∑ j ∈ J, s i j * (u i * g j)) ≤
      ∑ i ∈ I, ∑ j ∈ J, s i j * (u i * v j) := by
    apply sum_le_sum
    intro i hi
    have h : 0 ≤ u i := by
      dsimp [u]
      linarith [(ha i hi).1]
    simp only [mul_comm (u i), ← mul_assoc, ← sum_mul]
    exact mul_le_mul_of_nonneg_right (hy i hi) h
  have comb : (∑ i ∈ I, ∑ j ∈ J, s i j * (2 * (f i * g j) - 1)) ≤
      ∑ i ∈ I, ∑ j ∈ J, s i j * (2 * (u i * v j) - 1) := by
    simp only [mul_sub, mul_one, mul_left_comm (s _ _) 2, sum_sub_distrib, ← mul_sum]
    linarith
  refine le_trans comb ?_
  rw [sum_mul]
  apply sum_le_sum
  intro i hi
  rw [mul_sum]
  apply sum_le_sum
  intro j hj
  obtain ⟨ha0, ha1⟩ := ha i hi
  obtain ⟨hc0, hc1⟩ := hc j hj
  obtain ⟨h0, h1⟩ := hs i hi j hj
  exact (mul_le_mul_of_nonneg_left (corner ha1 hc1) h0).trans
    (mul_le_of_le_one_left (mul_nonneg ha0 hc0) h1)

#print axioms corner
#print axioms joint
end TwoMarks
