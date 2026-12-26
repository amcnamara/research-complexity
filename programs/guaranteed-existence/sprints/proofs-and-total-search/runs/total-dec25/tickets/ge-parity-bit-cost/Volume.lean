import MixedCover
import Price

/-! Explicit upper bound for a Hamming ball, without asymptotics.
Each three-bit word contributes three binary coordinates. -/
namespace NameBits
open Module Finset Mobile
open scoped Classical
noncomputable section
attribute [local instance] Fintype.ofFinite
open Real
variable {t : ℕ}

theorem encoded : Function.Injective (support (t := t)) := by
  intro v w eq
  funext i j
  have h : (i,j) ∈ support v ↔ (i,j) ∈ support w := by rw [eq]
  simp only [support,mem_filter,mem_univ,true_and] at h
  exact (show ∀ a b : K, (a ≠ 0 ↔ b ≠ 0) → a = b by decide) _ _ h

theorem ball_volume (t H : ℕ) :
    ((ball t H).card : ℝ) ≤ 128^H * (129/128)^(t*3) := by
  have one (v : Tag t) (h : v ∈ ball t H) :
      (1:ℝ) ≤ 128^H * (1/128)^(support v).card := by
    rw [one_div,inv_pow,← div_eq_mul_inv,le_div_iff₀ (by positivity),one_mul]
    exact pow_le_pow_right₀ (by norm_num) (mem_filter.mp h).2
  have le := sum_le_sum one
  rw [sum_const,nsmul_eq_mul,mul_one,← mul_sum] at le
  refine le.trans (mul_le_mul_of_nonneg_left ?_ (by positivity))
  have all := prod_one_add (f := fun _ : Index t => (1/128:ℝ)) univ
  simp only [prod_const,card_univ,Index,Fintype.card_prod,Fintype.card_fin] at all
  rw [show (129/128:ℝ) = 1+1/128 by norm_num,all]
  rw [← sum_image (f := fun s : Finset (Index t) => (1/128:ℝ)^s.card)
    (s := ball t H) (g := support) encoded.injOn]
  exact sum_le_sum_of_subset_of_nonneg (fun _ _ => mem_powerset.mpr (subset_univ _))
    (fun _ _ _ => by positivity)

theorem volume_pow (t : ℕ) :
    ((ball t (t/64)).card : ℝ)^64 ≤ ((2:ℝ)^10)^t := by
  refine (pow_le_pow_left₀ (by positivity) (ball_volume t (t/64)) 64).trans ?_
  rw [mul_pow,← pow_mul,← pow_mul (129/128:ℝ),Nat.mul_assoc t 3 64,
    Nat.mul_comm t (3*64),pow_mul (129/128:ℝ)]
  have h : t/64 * 64 ≤ t := by omega
  have small : (128:ℝ)*(129/128)^192 ≤ 2^10 := by norm_num
  exact (mul_le_mul_of_nonneg_right (pow_le_pow_right₀ (by norm_num) h)
    (by positivity)).trans (by rw [← mul_pow]; exact pow_le_pow_left₀ (by positivity) small _)

theorem volume_pos (t H : ℕ) : 1 ≤ ((ball t H).card : ℝ) := by
  have h : 0 ∈ ball t H := by simp [ball,support]
  exact_mod_cast (card_pos.mpr (show (ball t H).Nonempty from ⟨_,h⟩) : 0 < (ball t H).card)

theorem volume_bits (t : ℕ) :
    bits (ball t (t/64)).card ≤ (5/32:ℝ)*t := by
  have pos : 0 < ((ball t (t/64)).card : ℝ) := lt_of_lt_of_le zero_lt_one (volume_pos _ _)
  have l := log_le_log (by positivity) (volume_pow t)
  rw [log_pow,log_pow,log_pow] at l
  norm_num at l
  unfold bits
  apply (div_le_iff₀ (log_pos (by norm_num : (1:ℝ) < 2))).mpr
  linarith

#print axioms NameBits.volume_bits
end
end NameBits
