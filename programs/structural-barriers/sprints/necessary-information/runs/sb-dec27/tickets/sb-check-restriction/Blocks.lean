import Mathlib.Algebra.Order.BigOperators.Expect
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Compare the expected clipped score at a planted match to the score
when all blocks miss. The posterior and test may vary with the background.
The two mean square premises of blockBound come from information bounds. -/

noncomputable section
open Finset
open scoped BigOperators
namespace RestrictionCheck
variable {B Ω : Type} [Fintype B] [Fintype Ω] [Nonempty Ω]

def miss (π : B → ℝ) (x : B) : ℝ := (1 - π x) / 4095
def variation (π : B → ℝ) : ℝ := (∑ x, |π x - 1/4096|) / 2

private lemma comparison (size : Fintype.card B = 4096) (π g : B → ℝ)
    (total : ∑ x, π x = 1) (lo : ∀ x, 0 ≤ g x) (hi : ∀ x, g x ≤ 1) :
    (∑ x, π x * g x) ≤
      (∑ x, miss π x * g x) + 4096 / 4095 * variation π := by
  have centered : ∑ x, (π x - 1/4096) = 0 := by
    rw [sum_sub_distrib, total, sum_const, card_univ, size, nsmul_eq_mul]
    norm_num
  have one (x : B) :
      π x * g x - miss π x * g x ≤
        2048 / 4095 * (|π x - 1/4096| + (π x - 1/4096)) := by
    unfold miss
    rcases le_total (π x - 1/4096) 0 with h | h
    · rw [abs_of_nonpos h]
      linarith only [mul_nonpos_of_nonpos_of_nonneg h (lo x)]
    · rw [abs_of_nonneg h]
      linarith only [mul_nonneg h (sub_nonneg.mpr (hi x))]
  have result := sum_le_sum (s := univ) (fun x _ => one x)
  rw [sum_sub_distrib, ← Finset.mul_sum, sum_add_distrib, centered] at result
  unfold variation
  linarith only [result]

private lemma missBound (size : Fintype.card B = 4096) (π g : B → ℝ)
    (total : ∑ x, π x = 1) (hi : ∀ x, π x ≤ 1) :
    (∑ x, miss π x * g x) ≤ 1/32 + 8 * ∑ x, miss π x * (g x)^2 := by
  have norm : ∑ x, miss π x = 1 := by
    unfold miss
    simp only [div_eq_mul_inv]
    rw [← Finset.sum_mul, sum_sub_distrib, total, sum_const, card_univ, size, nsmul_eq_mul]
    norm_num
  have one (x : B) : miss π x * g x ≤
      miss π x * (1/32) + 8 * (miss π x * (g x)^2) := by
    have pos : 0 ≤ miss π x := div_nonneg (sub_nonneg.mpr (hi x)) (by norm_num)
    linarith only [mul_nonneg pos (sq_nonneg (16*g x-1))]
  have result := sum_le_sum (s := univ) (fun x _ => one x)
  rwa [sum_add_distrib, ← Finset.sum_mul, ← Finset.mul_sum, norm, one_mul] at result

/-- Ω can be the uniform source of a block index, a supplier string and
the other mismatches. The numerical assumptions are mean squares. -/
theorem blockBound (size : Fintype.card B = 4096) (π g : Ω → B → ℝ)
    (total : ∀ z, ∑ x, π z x = 1) (cap : ∀ z x, π z x ≤ 1)
    (lo : ∀ z x, 0 ≤ g z x) (hi : ∀ z x, g z x ≤ 1)
    (supply : (𝔼 z, (variation (π z))^2) ≤ (1/16 + 1/1024)/2)
    (report : (𝔼 z, ∑ x, miss (π z) x * (g z x)^2) ≤ 1/256) :
    (𝔼 z, ∑ x, π z x * g z x) < 1/4 := by
  have one (z : Ω) : (∑ x, π z x * g z x) ≤
      (1/32 + 8 * ∑ x, miss (π z) x * (g z x)^2) +
        (3/32 + 11/4 * (variation (π z))^2) := by
    refine (comparison size (π z) (g z) (total z) (lo z) (hi z)).trans
      (add_le_add (missBound size (π z) (g z) (total z) (cap z)) ?_)
    linarith only [sq_nonneg (11 * variation (π z) - 2 * (4096/4095 : ℝ))]
  have b := expect_le_expect (s := univ) fun z _ => one z
  simp_rw [expect_add_distrib, Fintype.expect_const, ← Finset.mul_expect] at b
  refine lt_of_le_of_lt b ?_
  have t := add_le_add
    (add_le_add (le_refl (1/32 : ℝ)) (mul_le_mul_of_nonneg_left report (by norm_num : (0:ℝ) ≤ 8)))
    (add_le_add (le_refl (3/32 : ℝ)) (mul_le_mul_of_nonneg_left supply (by norm_num : (0:ℝ) ≤ 11/4)))
  exact t.trans_lt (by norm_num)

#print axioms blockBound
end RestrictionCheck
