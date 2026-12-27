import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.BigOperators.Group.List.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

/-! Two steps of the explicit signed construction.
The recurrence can be read in either direction. -/
namespace VolumeWeights
open Finset

inductive Chain (n : ℤ) : List ℤ → Prop
  | last (v : ℤ) (h : 3 ≤ v) : Chain n [v]
  | step (u v : ℤ) (xs : List ℤ) (h : Chain n (v :: xs))
      (lower : n*v-(n+1) ≤ u) : Chain n (u :: v :: xs)

/-- Every nonempty suffix starts with more than the other terms plus one. -/
theorem dominate {n : ℤ} (hn : 5 ≤ n) {xs : List ℤ} (h : Chain n xs) :
    ∀ y ys, xs = y :: ys → 3 ≤ y ∧ 1 + ys.sum < y := by
  induction h with
  | last v hv =>
    intro y ys e
    cases e
    simp [hv]
    omega
  | step u v xs _ lo ih =>
    intro y ys e
    cases e
    have p := ih v xs rfl
    have := mul_nonneg (show 0 ≤ n-5 by omega) (show 0 ≤ v-1 by omega)
    simp only [List.sum_cons]
    constructor <;> nlinarith

/-- The right and left integer weights have the same total after switching. -/
theorem same {I J : Type} [Fintype I] [Fintype J] (B : I → J → ℤ)
    (p : I → ℤ) (q : J → ℤ)
    (row : ∀ i, ∑ j, B i j * q j = 1)
    (col : ∀ j, ∑ i, p i * B i j = 1) :
    ∑ i, p i = ∑ j, q j := by
  calc
    ∑ i, p i = ∑ i, p i * ∑ j, B i j * q j := by simp [row]
    _ = ∑ j, (∑ i, p i * B i j) * q j := by
      simp only [mul_sum, sum_mul, mul_assoc]
      rw [sum_comm]
    _ = ∑ j, q j := by simp [col]

/-- Entry expansion with two copies of each sign converts a repeated
signed sum of one to the required omission count. -/
theorem omitted {I : Type} [Fintype I] (row q : I → ℤ)
    (h : ∑ i, row i * q i = 1) :
    ∑ i, (1 - row i) * q i = (∑ i, q i) - 1 := by
  simp only [sub_mul, one_mul, sum_sub_distrib, h]

#print axioms dominate
#print axioms same
#print axioms omitted
end VolumeWeights
