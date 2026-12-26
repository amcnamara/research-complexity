import Names
import Mathlib.Analysis.SpecialFunctions.Log.Basic

/-! Convert the probability inequality to costs in bits. -/
namespace NameBits
open Module Finset Mobile
open scoped Classical
noncomputable section
attribute [local instance] Fintype.ofFinite
open Real

def bits (x : ℝ) := log x / log 2

theorem numeric {t r n m : ℕ}
    (bound : 1 ≤ (m : ℝ)*(2^n+1)*(3/4)^(t-r-n-1)) :
    (t:ℝ) ≤ r + (n:ℝ) + 1 + (bits m + bits (2^n+1)) / bits (4/3) := by
  have pos : 0 < (m:ℝ) := by
    by_contra! z
    have zero : (m:ℝ) = 0 := le_antisymm z (by positivity)
    norm_num [zero] at bound
  have l2 : 0 < log 2 := log_pos (by norm_num)
  have l3 : 0 < log (4/3) := log_pos (by norm_num)
  have b := log_le_log (by norm_num) bound
  rw [log_one,log_mul (by positivity) (by positivity),log_mul (by positivity) (by positivity),
    log_pow,show log (3/4) = -log (4/3) by rw [← log_inv]; norm_num] at b
  have cast : (t:ℝ) ≤ (r:ℝ)+n+1+((t-r-n-1 : ℕ) : ℝ) := by
    exact_mod_cast (show t ≤ r+n+1+(t-r-n-1) by omega)
  refine cast.trans (add_le_add le_rfl ?_)
  unfold bits
  rw [← add_div,le_div_iff₀ (div_pos l3 l2),← mul_div_assoc]
  apply div_le_div_of_nonneg_right _ l2.le
  linarith

theorem linear {t r n L : ℕ} (large : 1 < L)
    (bound : 1 ≤ ((L-1 : ℕ) : ℝ)*(2^n+1)*(3/4)^(t-r-n-1)) :
    (t : ℝ) / (1+1/bits (4/3)) ≤ bits L + r + n + 1 := by
  have l2 : 0 < log 2 := log_pos (by norm_num)
  have l3 : 0 < bits (4/3) := div_pos (log_pos (by norm_num)) l2
  have b : bits ((L-1 : ℕ) : ℝ) ≤ bits L :=
    div_le_div_of_nonneg_right (log_le_log
      (by exact_mod_cast (show 0 < L-1 by omega)) (by exact_mod_cast Nat.sub_le L 1)) l2.le
  have c : bits (2^n+1) ≤ (n:ℝ)+1 := by
    have pow : (2:ℝ)^n+1 ≤ 2^(n+1) := by
      have : (1:ℝ) ≤ 2^n := one_le_pow₀ (by norm_num)
      rw [pow_succ]; linarith
    have e := log_le_log (by positivity) pow
    rw [log_pow,Nat.cast_add,Nat.cast_one] at e
    exact (div_le_iff₀ l2).mpr e
  have pos : 0 ≤ bits L :=
    div_nonneg (log_nonneg (by exact_mod_cast large.le)) l2.le
  apply (div_le_iff₀ (by positivity : 0 < 1+1/bits (4/3))).mpr
  refine (numeric bound).trans ?_
  calc
    _ ≤ ((r:ℝ)+n+1) + (bits L+(n+1)) / bits (4/3) :=
      add_le_add le_rfl (div_le_div_of_nonneg_right (add_le_add b c) l3.le)
    _ ≤ _ := by
      have h : 0 ≤ (r:ℝ)/bits (4/3) := by positivity
      simp only [div_eq_mul_inv] at h ⊢
      linarith

variable {t r n : ℕ} {W : Type} [Fintype W]

theorem bit_cost (root : W) (w : W → Tag t) (s p : Name t W)
    (H : W → Decoder (eraseSite t) n r)
    (source : ∀ x, balance s p root x = -1) (correct : Correct root w s p H) :
    (t : ℝ) / (1+1/bits (4/3)) ≤ bits (Fintype.card W) + r + n + 1 := by
  have bound := endpoint root w s p H source correct
  apply linear _ bound
  by_contra! small
  rw [Nat.sub_eq_zero_of_le small] at bound
  norm_num at bound

#print axioms NameBits.numeric
#print axioms NameBits.bit_cost
end
end NameBits
