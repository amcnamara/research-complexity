import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! A finite conditional count estimate for the two permutations in binary.md.
The geometric bound on the number of extensions of a prefix is a hand premise.
No independence of successive blocks is assumed. -/

namespace CapSections

open Finset

variable {Ω : Type} [Fintype Ω]

def hit (x y : ℕ) : ℝ := if y = x then 0 else 1

structure Counts (Ω : Type) [Fintype Ω] (p : ℝ) (n : ℕ) where
  X : ℕ → Ω → ℕ
  init : ∀ w, X 0 w = 0
  move : ∀ i, i < n → ∀ w, X (i+1) w = X i w ∨ X (i+1) w = X i w + 1
  frac : ∀ i, i < n → ∀ j,
    p * ((univ.filter (fun w => X i w = j)).card : ℝ) ≤
      ∑ w ∈ univ.filter (fun w => X i w = j), hit j (X (i+1) w)

namespace Counts

variable {p : ℝ} {n : ℕ} (C : Counts Ω p n)

theorem fiber (i : ℕ) (hi : i < n) (j : ℕ) :
    ∑ w ∈ univ.filter (fun w => C.X i w = j), (1/2 : ℝ) ^ C.X (i+1) w ≤
      (1 - p/2) * ∑ w ∈ univ.filter (fun w => C.X i w = j), (1/2 : ℝ) ^ C.X i w := by
  let S := univ.filter (fun w => C.X i w = j)
  let b : ℝ := (1/2 : ℝ) ^ j
  have h0 : 0 ≤ b := by unfold b; positivity
  have a : ∑ w ∈ S, (1/2 : ℝ) ^ C.X i w = (S.card : ℝ) * b := by
    calc
      _ = ∑ _w ∈ S, b := Finset.sum_congr rfl fun w hw => by
        rw [(mem_filter.mp hw).2]
      _ = _ := by simp
  have t : ∑ w ∈ S, (1/2 : ℝ) ^ C.X (i+1) w =
      (S.card : ℝ) * b - (∑ w ∈ S, hit j (C.X (i+1) w)) * (b/2) := by
    rw [← a, sum_mul, ← sum_sub_distrib]
    apply Finset.sum_congr rfl
    intro w hw
    have h : C.X i w = j := (mem_filter.mp hw).2
    rcases C.move i hi w with he | he
    · simp [he, h, hit]
    · rw [he, h, pow_succ]
      simp [hit, b]
      ring
  have hf : p * (S.card : ℝ) ≤ ∑ w ∈ S, hit j (C.X (i+1) w) := C.frac i hi j
  rw [t, a]
  linarith only [mul_le_mul_of_nonneg_right hf h0]

theorem step (i : ℕ) (hi : i < n) :
    ∑ w, (1/2 : ℝ) ^ C.X (i+1) w ≤ (1 - p/2) * ∑ w, (1/2 : ℝ) ^ C.X i w := by
  let A := univ.image (C.X i)
  have h : ∀ w ∈ (univ : Finset Ω), C.X i w ∈ A := fun w hw => mem_image_of_mem _ hw
  rw [← sum_fiberwise_of_maps_to h (fun w => (1/2 : ℝ) ^ C.X (i+1) w),
      ← sum_fiberwise_of_maps_to h (fun w => (1/2 : ℝ) ^ C.X i w), mul_sum]
  exact Finset.sum_le_sum fun j _ => C.fiber i hi j

theorem moment (hp : p ≤ 1) (i : ℕ) (hi : i ≤ n) :
    ∑ w, (1/2 : ℝ) ^ C.X i w ≤ (1 - p/2) ^ i * Fintype.card Ω := by
  induction i with
  | zero => simp [C.init]
  | succ i ih =>
    apply (C.step i hi).trans
    rw [pow_succ', mul_assoc]
    exact mul_le_mul_of_nonneg_left (ih (by omega)) (by linarith)

theorem tail (hp : p ≤ 1) (m : ℕ) :
    ((univ.filter (fun w => C.X n w ≤ m)).card : ℝ) * (1/2 : ℝ) ^ m ≤
      (1 - p/2) ^ n * Fintype.card Ω := by
  let S := univ.filter (fun w => C.X n w ≤ m)
  calc
    _ = ∑ _w ∈ S, (1/2 : ℝ) ^ m := by simp [S]
    _ ≤ ∑ w ∈ S, (1/2 : ℝ) ^ C.X n w := by
      apply Finset.sum_le_sum
      intro w hw
      exact pow_le_pow_of_le_one (by norm_num) (by norm_num) (mem_filter.mp hw).2
    _ ≤ ∑ w, (1/2 : ℝ) ^ C.X n w :=
      Finset.sum_le_sum_of_subset_of_nonneg (subset_univ _) fun _ _ _ => by positivity
    _ ≤ _ := C.moment hp n le_rfl

end Counts

#print axioms Counts.moment
#print axioms Counts.tail

end CapSections
