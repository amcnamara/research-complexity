import Mathlib.Data.Real.Archimedean
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset

/-! Multiplicative closed-walk criterion on the support of a proposed diagonal. -/
namespace ReuseCycles

variable {ι : Type*}

/-- Products of entries along directed walks, with the empty walk allowed. -/
inductive Walk (M : ι → ι → ℝ) : ι → ι → ℝ → Prop
  | nil (i) : Walk M i i 1
  | step {i j b} (k) (h : Walk M i j b) : Walk M i k (b * M j k)

def Safe (M : ι → ι → ℝ) : Prop := ∀ i b, Walk M i i b → 1 ≤ b

theorem potential {M : ι → ι → ℝ} (root : ι) (hn : ∀ i j, 0 ≤ M i j) :
    Safe M ↔ ∃ v : ι → ℝ, (∀ i, 0 < v i) ∧ ∀ i j, v j ≤ v i * M i j := by
  constructor
  · intro h
    have pos (i j) : 0 < M i j := by
      have hh := h i _ (.step i (.step j (.nil i)))
      by_contra hp
      rw [le_antisymm (not_lt.mp hp) (hn i j), mul_zero, zero_mul] at hh
      exact (not_le.mpr one_pos) hh
    let P (i : ι) := {x | Walk M root i x}
    have ne (i) : (P i).Nonempty := ⟨_, Walk.step i (Walk.nil root)⟩
    have lb (i) : 1 / M i root ∈ lowerBounds (P i) := by
      intro x hx
      exact (div_le_iff₀ (pos i root)).mpr (h root _ (.step root hx))
    refine ⟨fun i => sInf (P i), fun i => ?_, fun i j => ?_⟩
    · exact lt_of_lt_of_le (div_pos one_pos (pos i root)) (le_csInf (ne i) (fun _ h => lb i h))
    · apply (div_le_iff₀ (pos i j)).mp
      apply le_csInf (ne i)
      intro x hx
      exact (div_le_iff₀ (pos i j)).mpr (csInf_le (show BddBelow (P j) from
        ⟨_, lb j⟩) (show x * M i j ∈ P j from Walk.step j hx))
  · rintro ⟨v, hv, h⟩ i b hb
    have bound {i j b} (hw : Walk M i j b) : v j ≤ v i * b := by
      induction hw with
      | nil => simp
      | @step j b k _ ih =>
        rw [← mul_assoc]
        exact le_trans (h j k) (mul_le_mul_of_nonneg_right ih (hn j k))
    refine le_of_not_gt fun ht => ?_
    have hh := mul_lt_mul_of_pos_left ht (hv i)
    rw [mul_one] at hh
    exact (not_lt.mpr (bound hb)) hh

/-- The proposed diagonal d is strictly positive. A may have off-diagonal zeros. -/
theorem diagonal {A : ι → ι → ℝ} {d : ι → ℝ} (root : ι)
    (hn : ∀ i j, 0 ≤ A i j) (hd : ∀ i, 0 < d i) :
    Safe (fun i j => A i j / d i) ↔
      ∃ u v : ι → ℝ, (∀ i, 0 < u i ∧ 0 < v i) ∧
        (∀ i, u i * v i = d i) ∧ ∀ i j, u i * v j ≤ A i j := by
  rw [potential root (fun i j => div_nonneg (hn i j) (hd i).le)]
  constructor
  · rintro ⟨v, hv, h⟩
    refine ⟨fun i => d i / v i, v, fun i => ⟨div_pos (hd i) (hv i), hv i⟩,
      fun i => div_mul_cancel₀ _ (hv i).ne', fun i j => ?_⟩
    have hx := h i j
    rw [← mul_div_assoc, le_div_iff₀ (hd i)] at hx
    rw [div_mul_eq_mul_div, div_le_iff₀ (hv i), mul_comm, mul_comm (A i j)]
    exact hx
  · rintro ⟨u, v, hv, he, h⟩
    refine ⟨v, fun i => (hv i).2, fun i j => ?_⟩
    rw [← mul_div_assoc, le_div_iff₀ (hd i), ← he i,
      mul_comm (v j), mul_comm (u i), mul_assoc]
    exact mul_le_mul_of_nonneg_left (h i j) (hv i).2.le

/-- Summing valid tests over a partial diagonal cover. Each row of p
is the diagonal-share vector of a dominated term. -/
theorem cover {κ : Type*} [Fintype ι] [Fintype κ] (p : κ → ι → ℝ) (x : ι → ℝ)
    (c : ℝ) (hx : ∀ i, 0 ≤ x i) (hcover : ∀ i, c ≤ ∑ k, p k i)
    (htest : ∀ k, ∑ i, x i * p k i ≤ 1) :
    (∑ i, x i) * c ≤ (Fintype.card κ : ℝ) := by
  calc
    _ = ∑ i, x i * c := Finset.sum_mul ..
    _ ≤ ∑ i, x i * ∑ k, p k i := Finset.sum_le_sum fun i _ =>
        mul_le_mul_of_nonneg_left (hcover i) (hx i)
    _ = ∑ k, ∑ i, x i * p k i := by simp_rw [Finset.mul_sum]; rw [Finset.sum_comm]
    _ ≤ ∑ _k : κ, (1 : ℝ) := Finset.sum_le_sum fun k _ => htest k
    _ = _ := by simp

#print axioms potential
#print axioms diagonal
#print axioms cover
end ReuseCycles
