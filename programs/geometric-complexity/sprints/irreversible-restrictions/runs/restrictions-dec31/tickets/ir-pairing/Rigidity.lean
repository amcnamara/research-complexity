import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Max
import Mathlib.Order.Interval.Finset.Fin
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace IrPair
open Finset

/-- The earlier input is p = r or p = r - z. It is nonnegative.
To cancel a positive edge, use the orientation supported on the inactive
side of the later comparison. To cancel a negative one use the active side. -/
theorem removeEdge (y p a : ℝ) (hp : 0 ≤ p)
    (side : if 0 ≤ a then y ≤ 0 ∨ p = 0 else 0 < y ∨ p = 0) :
    max 0 (y - a * p) = max 0 y + max 0 (-a) * p ∧
      (0 < y - a * p ↔ 0 < y) := by
  split at side
  · rename_i ha
    rw [max_eq_left (neg_nonpos.mpr ha)]
    rcases side with h | h
    · have low : y - a * p ≤ 0 := sub_nonpos.mpr (h.trans (mul_nonneg ha hp))
      simp [max_eq_left h, max_eq_left low, not_lt.mpr h, not_lt.mpr low]
    · simp [h]
  · rename_i ha
    have pos := neg_pos.mpr (lt_of_not_ge ha)
    rw [max_eq_right pos.le]
    rcases side with h | h
    · have low : y ≤ y - a * p := (le_sub_self_iff _).mpr (mul_nonpos_of_nonpos_of_nonneg
        (lt_of_not_ge ha).le hp)
      rw [max_eq_right h.le, max_eq_right (h.le.trans low)]
      constructor
      · ring
      · exact iff_of_true (h.trans_le low) h
    · simp [h]

/-- Expand an arbitrary signed change of the endpoint slack products.
Here u and t are the already weighted upper and lower slacks. -/
theorem collect {I : Type*} [Fintype I] (r z v u t : I → ℝ) (a : I → I → ℝ)
    (gap : ∀ j, z j = v j + ∑ i, a i j * r i) :
    ∑ i, (r i * u i + (r i - z i) * t i) =
      (∑ i, r i * (u i + t i - ∑ j, a i j * t j)) - ∑ i, v i * t i := by
  simp_rw [sub_mul, gap, add_mul, sum_mul, mul_sub, mul_add, mul_sum,
    sum_add_distrib, sum_sub_distrib]
  have swap : (∑ j, ∑ i, a i j * r i * t j) = ∑ i, ∑ j, r i * (a i j * t j) := by
    rw [sum_comm]
    apply sum_congr rfl
    intro i _
    apply sum_congr rfl
    intro j _
    ring
  simp only [sum_add_distrib, swap]
  ring

/-- On either side, apply to the difference of two moves with matching
terminal shifts. For every nonterminal, two marked columns have the
same endpoint but different widths. -/
theorem determined {n : ℕ} {J : Type*} (a : Fin n → Fin n → ℝ)
    (s : Fin n → J → Bool) (W : Fin n → J → ℝ)
    (d : Fin n → Bool → ℝ) (shift : Fin n → ℝ)
    (pos : ∀ i j, 0 < W i j) (both : ∀ i b, ∃ j, s i j = b)
    (variation : ∀ i, shift i = 0 ∨
      ∃ x y, s i x = s i y ∧ W i x ≠ W i y)
    (law : ∀ i j, d i (s i j) * W i j = shift i +
        ∑ k ∈ Ioi i, a i k * (if s k j then d k true * W k j else 0)) :
    ∀ i b, d i b = 0 := by
  classical
  let bad := univ.filter fun i => ∃ b, d i b ≠ 0
  by_contra! h
  obtain ⟨i,b,hb⟩ := h
  have ne : bad.Nonempty := ⟨i, mem_filter.mpr ⟨mem_univ _, b, hb⟩⟩
  let g := bad.max' ne
  have top : ∀ j, d g (s g j) * W g j = shift g := by
    intro j
    rw [law]
    suffices (∑ k ∈ Ioi g, a g k * (if s k j then d k true * W k j else 0)) = 0 by
      rw [this, add_zero]
    apply sum_eq_zero
    intro k hk
    have dz : d k true = 0 := by
      by_contra hk'
      have mem : k ∈ bad := mem_filter.mpr ⟨mem_univ _, true, hk'⟩
      exact (not_le.mpr (mem_Ioi.mp hk)) (le_max' bad k mem)
    simp [dz]
  have zero : shift g = 0 := by
    rcases variation g with h | ⟨x,y,hxy,hw⟩
    · exact h
    have hx := top x
    rw [hxy] at hx
    have prod : d g (s g y) * (W g x - W g y) = 0 := by rw [mul_sub, hx, top, sub_self]
    have hd := (mul_eq_zero.mp prod).resolve_right (sub_ne_zero.mpr hw)
    rw [← top y, hd, zero_mul]
  obtain ⟨b,hb⟩ := (mem_filter.mp (max'_mem bad ne)).2
  obtain ⟨j,hj⟩ := both g b
  have hz := top j
  rw [hj, zero] at hz
  exact hb ((mul_eq_zero.mp hz).resolve_right (pos g j).ne')

#print axioms removeEdge
#print axioms collect
#print axioms determined
end IrPair
