import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Structural calculation. A row z contains the word and auxiliary
   randomness. Miss z may be chosen after seeing all of it. -/
namespace CoverTest
open Finset
variable {G Ω : Type*} [Fintype G] [DecidableEq G] [Fintype Ω]

def bit (g : G) (s : Finset G) : ℝ := if g ∈ s then 1 else 0

theorem accounting (w : Ω → ℝ) (s : Ω → Finset G) :
    ∑ g, ∑ z, w z * bit g (s z) = ∑ z, w z * (s z).card := by
  rw [sum_comm]
  apply sum_congr rfl
  intro z _
  rw [← mul_sum]
  unfold bit
  rw [← sum_filter, show univ.filter (fun g => g ∈ s z) = s z by ext; simp]
  simp

def failure (draw hit : Finset G) : ℝ := if draw ⊆ hit then 0 else 1

omit [Fintype G] in
theorem row (draw hit M : Finset G) (J L D : ℝ)
    (pos : 0 < J) (size : (M.card : ℝ) ≤ J)
    (len : 0 ≤ L) (nn : 0 ≤ D)
    (deficit : L * ((M.card : ℝ)/J - D) ≤ (↑(draw ∩ M).card : ℝ)) :
    L * ((M.card : ℝ)/J - D - failure draw hit) ≤ (↑(hit ∩ M).card : ℝ) := by
  by_cases good : draw ⊆ hit
  · simp only [failure, if_pos good, sub_zero]
    apply deficit.trans
    exact Nat.cast_le.mpr (card_le_card (inter_subset_inter good (Subset.refl M)))
  · simp only [failure, if_neg good]
    have a : (M.card : ℝ)/J ≤ 1 := (div_le_one pos).mpr size
    exact le_trans (mul_nonpos_of_nonneg_of_nonpos len (by linarith))
      (Nat.cast_nonneg _)

theorem omissions (w D : Ω → ℝ) (draw hit miss : Ω → Finset G)
    (F : Finset (Finset G)) (L h : ℝ)
    (pos : 0 < (Fintype.card G : ℝ)) (len : 0 ≤ L)
    (weights : ∀ z, 0 ≤ w z) (nn : ∀ z, 0 ≤ D z)
    (legal : ∀ z, miss z ∈ F)
    (missMean : ∀ g, 1 - h ≤ ∑ z, w z * bit g (miss z))
    (simultaneous : ∀ z, ∀ M ∈ F,
       L * ((M.card : ℝ)/Fintype.card G - D z) ≤ (↑(draw z ∩ M).card : ℝ)) :
    L * (1 - h - ∑ z, w z * D z - ∑ z, w z * failure (draw z) (hit z)) ≤
      ∑ g, ∑ z, w z * bit g (hit z ∩ miss z) := by
  have a := sum_le_sum (s := univ) (fun g _ => missMean g)
  rw [accounting, sum_const, card_univ, nsmul_eq_mul] at a
  have b : 1 - h ≤ (∑ z, w z * (miss z).card) / (Fintype.card G : ℝ) := by
    rw [le_div_iff₀ pos, mul_comm]
    exact a
  have c (z : Ω) := row (draw z) (hit z) (miss z) _ _ _ pos
    (Nat.cast_le.mpr (card_le_univ _)) len (nn z) (simultaneous z _ (legal z))
  rw [accounting w (fun z => hit z ∩ miss z)]
  apply le_trans _ (sum_le_sum (s := univ) (fun z _ =>
    mul_le_mul_of_nonneg_left (c z) (weights z)))
  apply le_trans (mul_le_mul_of_nonneg_left
    (sub_le_sub (sub_le_sub b le_rfl) le_rfl) len)
  simp_rw [div_eq_mul_inv, sum_mul]
  apply le_of_eq
  simp_rw [← sum_sub_distrib, mul_sum]
  apply sum_congr rfl
  intro z _
  ring

#print axioms accounting
#print axioms row
#print axioms omissions
end CoverTest
