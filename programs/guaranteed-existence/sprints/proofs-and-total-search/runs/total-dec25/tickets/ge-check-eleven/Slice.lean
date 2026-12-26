import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic

/-! Subrectangles inside a single validity set. Passing from their
discrepancy to signed rank-one terms loses at most four, independently
of the dimensions and of the number of values of either real factor. -/

namespace InsideLabel
open Finset

variable {I X Y : Type*}

theorem slice (A : Finset I) (h f : I → ℝ) (u C : ℝ) (hu : 0 ≤ u)
    (hf : ∀ i ∈ A, |f i| ≤ u)
    (test : ∀ S ⊆ A, |∑ i ∈ S, h i| ≤ C) :
    |∑ i ∈ A, f i * h i| ≤ u * (2*C) := by
  let S := A.filter fun i => 0 ≤ h i
  let T := A.filter fun i => ¬ 0 ≤ h i
  have hS : ∑ i ∈ S, |h i| = ∑ i ∈ S, h i :=
    sum_congr rfl (fun _ hi => abs_of_nonneg (mem_filter.mp hi).2)
  have hT : ∑ i ∈ T, |h i| = -(∑ i ∈ T, h i) := by
    rw [← sum_neg_distrib]
    exact sum_congr rfl (fun _ hi => abs_of_neg (lt_of_not_ge (mem_filter.mp hi).2))
  have split : (∑ i ∈ S, |h i|) + (∑ i ∈ T, |h i|) = ∑ i ∈ A, |h i| :=
    sum_filter_add_sum_filter_not A (fun i => 0 ≤ h i) _
  have l1 : ∑ i ∈ A, |h i| ≤ 2*C := by
    rw [← split, hS, hT, two_mul]
    exact add_le_add (le_trans (le_abs_self _) (test S (filter_subset _ _)))
      (le_trans (neg_le_abs _) (test T (filter_subset _ _)))
  calc
    _ ≤ ∑ i ∈ A, |f i * h i| := abs_sum_le_sum_abs _ _
    _ ≤ ∑ i ∈ A, u * |h i| := by
      refine sum_le_sum fun i hi => ?_
      rw [abs_mul]
      exact mul_le_mul_of_nonneg_right (hf i hi) (abs_nonneg _)
    _ ≤ _ := by rw [← mul_sum]; exact mul_le_mul_of_nonneg_left l1 hu

theorem rank (A : Finset X) (B : Finset Y) (H : X → Y → ℝ)
    (f : X → ℝ) (g : Y → ℝ) (u v C : ℝ) (hu : 0 ≤ u) (hv : 0 ≤ v)
    (hf : ∀ x ∈ A, |f x| ≤ u) (hg : ∀ y ∈ B, |g y| ≤ v)
    (test : ∀ S ⊆ A, ∀ T ⊆ B, |∑ x ∈ S, ∑ y ∈ T, H x y| ≤ C) :
    |∑ x ∈ A, ∑ y ∈ B, f x * g y * H x y| ≤ 4 * (u*v) * C := by
  let h (x : X) := ∑ y ∈ B, g y * H x y
  have stage : ∀ S ⊆ A, |∑ x ∈ S, h x| ≤ v * (2*C) := by
    intro S hS
    unfold h
    rw [sum_comm]
    simp_rw [← mul_sum]
    apply slice _ _ _ _ _ hv hg
    intro T hT
    rw [sum_comm]
    exact test S hS T hT
  calc
    _ = |∑ x ∈ A, f x * h x| := by simp_rw [h, mul_assoc, mul_sum]
    _ ≤ u * (2 * (v * (2*C))) := slice A h f u _ hu hf stage
    _ = _ := by ring

/-- A labelled real term can be tested on the support of its factors,
even when the two factors take arbitrary signed values. -/
theorem supported [Fintype X] [Fintype Y] (H : X → Y → ℝ)
    (good : X → Y → Prop) (f : X → ℝ) (g : Y → ℝ) (u v C : ℝ)
    (hu : 0 ≤ u) (hv : 0 ≤ v) (hf : ∀ x, |f x| ≤ u) (hg : ∀ y, |g y| ≤ v)
    (label : ∀ x y, f x * g y ≠ 0 → good x y)
    (test : ∀ (S : Finset X) (T : Finset Y),
      (∀ x ∈ S, ∀ y ∈ T, good x y) → |∑ x ∈ S, ∑ y ∈ T, H x y| ≤ C) :
    |∑ x, ∑ y, f x * g y * H x y| ≤ 4 * (u*v) * C := by
  classical
  let A := univ.filter fun x => f x ≠ 0
  let B := univ.filter fun y => g y ≠ 0
  have eq : (∑ x, ∑ y, f x * g y * H x y) =
      ∑ x ∈ A, ∑ y ∈ B, f x * g y * H x y := by
    symm
    calc
      _ = ∑ x ∈ A, ∑ y, f x * g y * H x y := by
        refine sum_congr rfl fun x _ => sum_subset (subset_univ B) ?_
        intro y _ hy
        have h : g y = 0 := by simpa [B] using hy
        simp [h]
      _ = _ := by
        refine sum_subset (subset_univ A) ?_
        intro x _ hx
        have h : f x = 0 := by simpa [A] using hx
        simp [h]
  rw [eq]
  apply rank A B H f g u v C hu hv (fun x _ => hf x) (fun y _ => hg y)
  intro S hS T hT
  apply test
  intro x hx y hy
  exact label x y (mul_ne_zero (mem_filter.mp (hS hx)).2 (mem_filter.mp (hT hy)).2)

#print axioms slice
#print axioms rank
#print axioms supported

end InsideLabel
