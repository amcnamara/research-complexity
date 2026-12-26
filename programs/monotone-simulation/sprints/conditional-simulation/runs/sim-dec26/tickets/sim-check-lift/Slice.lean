import Prefix
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.FieldSimp

/- For one group, compare an independent mask with a uniform fixed-size
   mask by averaging an arbitrary payoff over relabellings. -/
namespace LiftCheck
open Finset
noncomputable section

variable {α : Type} [Fintype α] [DecidableEq α]

def mass (b : ℝ) (H : Finset α) :=
  b ^ H.card * (1 - b) ^ (Fintype.card α - H.card)

def draw (b : ℝ) (f : Finset α → ℝ) :=
  ∑ H, mass b H * f H

def slice (D : Finset α) (f : Finset α → ℝ) :=
  (Fintype.card (Equiv.Perm α) : ℝ)⁻¹ * ∑ π : Equiv.Perm α, f (D.image π)

theorem relabel (f : Finset α → ℝ) (D E : Finset α) (h : D.card = E.card) :
    slice D f = slice E f := by
  obtain ⟨e, he⟩ := TableLaws.transport D E h
  unfold slice
  rw [← he]
  congr 1
  symm
  simp only [image_image]
  exact Equiv.sum_comp (Equiv.mulRight e) (fun π : Equiv.Perm α => f (D.image π))

theorem slice_anti (f : Finset α → ℝ) (ha : Antitone f) (D E : Finset α)
    (h : D.card ≤ E.card) : slice E f ≤ slice D f := by
  obtain ⟨T, ht, hc⟩ := exists_subset_card_eq h
  rw [← relabel f T D hc]
  exact mul_le_mul_of_nonneg_left (sum_le_sum fun _ _ => ha (image_mono _ ht)) (by positivity)

theorem slice_const (D : Finset α) (c : ℝ) : slice D (fun _ => c) = c := by
  have h : (Fintype.card (Equiv.Perm α) : ℝ) ≠ 0 := by exact_mod_cast Fintype.card_ne_zero
  simp only [slice, sum_const, card_univ, nsmul_eq_mul]
  exact inv_mul_cancel_left₀ h c

theorem slice_mono (D : Finset α) {f g : Finset α → ℝ} (h : ∀ X, f X ≤ g X) :
    slice D f ≤ slice D g :=
  mul_le_mul_of_nonneg_left (sum_le_sum fun _ _ => h _) (by positivity)

theorem symmetrize (b : ℝ) (f : Finset α → ℝ) :
    draw b f = draw b (fun H => slice H f) := by
  have fixed (π : Equiv.Perm α) : (∑ H, mass b H * f (H.image π)) = draw b f := by
    have h := π.finsetCongr.sum_comp (fun H => mass b H * f H)
    simpa only [draw, mass, Equiv.finsetCongr_apply, card_map, map_eq_image,
      Equiv.coe_toEmbedding, card_image_of_injective _ π.injective] using h
  unfold draw slice
  simp_rw [mul_left_comm (mass b _) (Fintype.card (Equiv.Perm α) : ℝ)⁻¹]
  rw [← mul_sum]
  simp only [mul_sum]
  rw [sum_comm]
  simp_rw [← mul_sum]
  simp_rw [fixed]
  exact (slice_const (∅ : Finset α) (draw b f)).symm

omit [DecidableEq α] in
theorem mass_pos (b : ℝ) (hb : 0 ≤ b) (hb' : b ≤ 1) (H : Finset α) :
    0 ≤ mass b H := mul_nonneg (pow_nonneg hb _) (pow_nonneg (sub_nonneg.mpr hb') _)

theorem moment (b z : ℝ) :
    draw b (fun H : Finset α => z ^ H.card) =
      (b*z + (1-b)) ^ Fintype.card α := by
  have h := Fintype.prod_add (fun _ : α => b*z) (fun _ => 1-b)
  simp only [prod_const, card_univ, card_compl, mul_pow] at h
  rw [h]
  exact sum_congr rfl fun H _ => mul_right_comm _ _ _

theorem draw_const (b c : ℝ) :
    draw b (fun _ : Finset α => c) = c := by
  have h := moment (α := α) b 1
  simp [draw, add_sub_cancel] at h
  simp [draw, ← sum_mul, h]

theorem envelope (b : ℝ) (hb' : b ≤ 1) (k n : ℕ) :
    (2:ℝ)^k * (b*(1/2)+(1-b))^n ≤ Real.exp ((k:ℝ) - b*n/2) := by
  have t : (2:ℝ) ≤ Real.exp 1 := by linarith [Real.add_one_le_exp 1]
  calc
    _ ≤ Real.exp 1 ^ k * Real.exp (-b/2) ^ n :=
      mul_le_mul (pow_le_pow_left₀ (by norm_num) t k)
        (pow_le_pow_left₀ (by linarith) (by linarith [Real.add_one_le_exp (-b/2)]) n)
        (pow_nonneg (by linarith) _) (by positivity)
    _ = _ := by rw [← Real.exp_nat_mul, ← Real.exp_nat_mul, ← Real.exp_add]; ring_nf

/-- The payoff can be any bounded decreasing function of the hidden zeros. -/
theorem oneBlock (b : ℝ) (hb : 0 ≤ b) (hb' : b ≤ 1)
    (D : Finset α) (f : Finset α → ℝ) (ha : Antitone f)
    (hf : ∀ H, 0 ≤ f H) (hf' : ∀ H, f H ≤ 1) :
    draw b f ≤ slice D f + Real.exp ((D.card:ℝ) - b*Fintype.card α/2) := by
  have hn : 0 ≤ slice D f := (slice_const D 0).symm.le.trans (slice_mono D hf)
  have step (H : Finset α) :
      slice H f ≤ slice D f + (2:ℝ)^D.card * (1/2)^H.card := by
    by_cases h : D.card ≤ H.card
    · exact le_add_of_le_of_nonneg (slice_anti f ha D H h) (by positivity)
    have small : 1 ≤ (2:ℝ)^D.card * (1/2)^H.card := by
      rw [one_div, inv_pow, ← div_eq_mul_inv]
      exact (one_le_div (by positivity)).mpr
        (pow_le_pow_right₀ (by norm_num) (le_of_not_ge h))
    exact (slice_mono H hf').trans ((slice_const H 1).le.trans
      (le_add_of_nonneg_of_le hn small))
  rw [symmetrize]
  calc
    _ ≤ draw b (fun H : Finset α => slice D f + (2:ℝ)^D.card * (1/2)^H.card) :=
      sum_le_sum fun H _ => mul_le_mul_of_nonneg_left (step H) (mass_pos b hb hb' H)
    _ = draw b (fun _ : Finset α => slice D f) +
          (2:ℝ)^D.card * draw b (fun H : Finset α => (1/2:ℝ)^H.card) := by
      simp only [draw, mul_add, sum_add_distrib, mul_sum]
      congr 1
      exact sum_congr rfl fun _ _ => mul_left_comm _ _ _
    _ ≤ _ := by
      rw [draw_const, moment]
      exact add_le_add le_rfl (envelope b hb' _ _)

#print axioms symmetrize
#print axioms oneBlock
end
end LiftCheck
