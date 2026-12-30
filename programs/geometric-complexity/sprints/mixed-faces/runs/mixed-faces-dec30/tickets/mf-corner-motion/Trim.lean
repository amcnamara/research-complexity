import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Max
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CornerMotion
open Finset

/-- Moment of one fair swap at a fixed level. The two arguments
record whether the winner and change reach that level. -/
theorem swap (x y : ℕ) (hx : x = 0 ∨ x = 1) (hy : y = 0 ∨ y = 1) :
    ((3/2:ℝ)^x * (4/9)^y + (3/2:ℝ)^y * (4/9)^x)/2 ≤ 1 := by
  rcases hx with rfl | rfl <;> rcases hy with rfl | rfl <;> norm_num

/-- Convert simultaneous threshold counts on retained labels to total
weight. Thresholds and values need not be integral or distinct. -/
theorem layer {ι : Type*} (J : Finset ι) (S : Finset ℝ) (x y : ι → ℝ)
    (hS : ∀ a ∈ S, 0 < a)
    (hx : ∀ i ∈ J, x i = 0 ∨ x i ∈ S) (hy : ∀ i ∈ J, 0 ≤ y i)
    (ht : ∀ a ∈ S, (∑ i ∈ J, if a ≤ x i then (1:ℝ) else 0) ≤
      2*(∑ i ∈ J, if a ≤ y i then (1:ℝ) else 0)) :
    ∑ i ∈ J, x i ≤ 2*∑ i ∈ J, y i := by
  classical
  induction S using Finset.induction_on_max generalizing x y with
  | h0 =>
      have he : ∑ i ∈ J, x i = 0 := sum_eq_zero (fun i hi => by simpa using hx i hi)
      rw [he]
      exact mul_nonneg (by norm_num) (sum_nonneg hy)
  | step a S hmax ih =>
      have ne : (insert (0:ℝ) S).Nonempty := ⟨0, mem_insert_self _ _⟩
      let b := (insert (0:ℝ) S).max' ne
      have hb : b = 0 ∨ b ∈ S := mem_insert.mp (max'_mem _ ne)
      have hb0 : 0 ≤ b := le_max' _ _ (mem_insert_self 0 S)
      have hbs : ∀ z ∈ S, z ≤ b :=
        fun z hz => le_max' _ _ (mem_insert_of_mem hz)
      have ha : 0 < a := hS a (mem_insert_self _ _)
      have hba : b < a := hb.elim (fun e => e.symm ▸ ha) (hmax b)
      have prev : ∑ i ∈ J, min (x i) b ≤ 2*∑ i ∈ J, min (y i) b := by
        apply ih (fun i => min (x i) b) (fun i => min (y i) b) (fun z hz => hS z (mem_insert_of_mem hz))
        · intro i hi
          rcases hx i hi with he | he
          · left
            rw [he, min_eq_left hb0]
          rcases mem_insert.mp he with he | he
          · rw [he, min_eq_right hba.le]
            exact hb
          right
          rwa [min_eq_left (hbs _ he)]
        · exact fun i hi => le_min (hy i hi) hb0
        · intro z hz
          simpa only [le_min_iff, hbs z hz, and_true] using ht z (mem_insert_of_mem hz)
      have left : ∑ i ∈ J, x i ≤ ∑ i ∈ J,
          (min (x i) b + (a-b)*(if a ≤ x i then (1:ℝ) else 0)) := by
        apply sum_le_sum
        intro i hi
        rcases hx i hi with he | he
        · simp [he, min_eq_left hb0, not_le.mpr ha]
        rcases mem_insert.mp he with he | he
        · simp [he, min_eq_right hba.le]
        simp [min_eq_left (hbs _ he), not_le.mpr (hmax _ he)]
      have right : ∑ i ∈ J, (min (y i) b + (a-b)*(if a ≤ y i then (1:ℝ) else 0))
          ≤ ∑ i ∈ J, y i := by
        apply sum_le_sum
        intro i hi
        split
        · rename_i e
          rw [min_eq_right (hba.le.trans e)]
          linarith
        · simp
      rw [sum_add_distrib, ← mul_sum] at left right
      have stepH := mul_le_mul_of_nonneg_left (ht a (mem_insert_self _ _))
        (sub_nonneg.mpr hba.le)
      linarith only [prev, left, right, stepH]

#print axioms swap
#print axioms layer
end CornerMotion

namespace CornerMotion
open Finset

/-- The winner total per factor is shared by all lines, even though
the sets of retained labels differ by line. -/
theorem shared {ι α : Type*} (I : Finset ι) (A : Finset α)
    (v c : ι → α → ℝ) (w : ι → ℝ) (C : ℝ)
    (hw : ∀ i ∈ I, 0 ≤ w i) (hv : ∀ i ∈ I, ∀ a ∈ A, 0 ≤ v i a)
    (ht : ∀ i ∈ I, ∀ a ∈ A, c i a ≤ 2*w i)
    (cap : ∀ i ∈ I, ∑ a ∈ A, v i a ≤ C) :
    ∑ i ∈ I, ∑ a ∈ A, v i a * c i a ≤ 2*C*∑ i ∈ I, w i := by
  rw [mul_sum]
  apply sum_le_sum
  intro i hi
  have h : ∑ a ∈ A, v i a*c i a ≤ ∑ a ∈ A, v i a*(2*w i) :=
    sum_le_sum fun a ha => mul_le_mul_of_nonneg_left (ht i hi a ha) (hv i hi a ha)
  rw [← sum_mul] at h
  linarith only [h, mul_le_mul_of_nonneg_right (cap i hi) (hw i hi)]

/-- Charge a physical row for at most k retained labels at each
coordinate line, with the same tilt on all the lines. -/
theorem reuse {α : Type*} (A : Finset α) (n e : α → ℝ) (k L : ℝ)
    (hk : 0 ≤ k) (hn : ∀ a ∈ A, n a ≤ k) (he : ∀ a ∈ A, 0 ≤ e a)
    (cap : ∑ a ∈ A, e a ≤ 2*L) :
    ∑ a ∈ A, n a*e a ≤ 2*k*L := by
  have h : ∑ a ∈ A, n a*e a ≤ ∑ a ∈ A, k*e a :=
    sum_le_sum fun a ha => mul_le_mul_of_nonneg_right (hn a ha) (he a ha)
  rw [← mul_sum] at h
  linarith only [h, mul_le_mul_of_nonneg_left cap hk]

/-- The coordinates away from the prescribed projection have no
effect on a difference that vanishes there. -/
theorem cancel {α : Type*} [DecidableEq α] (A E : Finset α) (e : E ⊆ A)
    (z y v : α → ℝ) (h : ∀ i ∈ A, i ∉ E → z i = y i) :
    ∑ i ∈ A, v i*(z i-y i) = ∑ i ∈ E, v i*(z i-y i) := by
  symm
  apply sum_subset e
  intro i hi he
  simp [h i hi he]

theorem diameter (d r t a b c e : ℝ) (hr : 0 < r) (ht : 0 ≤ t)
    (low : r*d ≤ a+b+c+e) (record : a ≤ r*t/16) (rare : b ≤ r*t/64)
    (small : c ≤ r*t/16) (clip : e ≤ r*t/64) : d ≤ t/4 := by
  apply le_of_mul_le_mul_left _ hr
  linarith only [low, record, rare, small, clip, mul_nonneg hr.le ht]

#print axioms shared
#print axioms reuse
#print axioms cancel
#print axioms diameter
end CornerMotion
