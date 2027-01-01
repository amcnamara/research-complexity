import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Tactic.Linarith

/- Two finite estimates for the degree comparison. Logs in the proof
   file are binary. The exponential inequality here uses natural units. -/
namespace Amplify
open Finset Real
variable {I : Type} [Fintype I]

theorem diagonal (v : I → ℝ) (cap : ∀ i, v i ≤ (Fintype.card I : ℝ) - 1)
    (cross : ∀ i j, i ≠ j → v i * v j ≤ 1) :
    ∑ i, v i ≤ (Fintype.card I : ℝ) := by
  classical
  by_cases h : ∀ i, v i ≤ 1
  · simpa using sum_le_sum (s := univ) (fun i _ => h i)
  push_neg at h
  obtain ⟨i, hi⟩ := h
  have all : v i * (∑ j ∈ univ.erase i, v j) ≤ (Fintype.card I : ℝ) - 1 := by
    rw [mul_sum]
    have b := sum_le_sum (s := univ.erase i)
      (fun j hj => cross i j (ne_of_mem_erase hj).symm)
    have count : 1 ≤ Fintype.card I := Fintype.card_pos_iff.mpr ⟨i⟩
    simpa only [sum_const, nsmul_eq_mul, mul_one, card_erase_of_mem (mem_univ i),
      card_univ, Nat.cast_sub count, Nat.cast_one] using b
  rw [← sum_erase_add _ v (mem_univ i)]
  apply le_of_mul_le_mul_left _ (show 0 < v i by linarith)
  nlinarith [mul_nonneg (sub_nonneg.mpr hi.le) (sub_nonneg.mpr (cap i))]

theorem commonLaw (w loss : I → ℝ) (L : ℝ) (pos : ∀ i, 0 ≤ w i)
    (unit : ∑ i, w i = 1) (cheap : ∑ i, w i * loss i ≤ L) :
    exp (-L) ≤ ∑ i, w i * exp (-loss i) := by
  have h : 1 ≤ ∑ i, w i * (L - loss i + 1) := by
    simp only [mul_add, mul_sub, mul_one, sum_add_distrib, sum_sub_distrib,
      ← sum_mul, unit]
    linarith
  calc
    exp (-L) = exp (-L) * 1 := by rw [mul_one]
    _ ≤ exp (-L) * ∑ i, w i * (L - loss i + 1) :=
      mul_le_mul_of_nonneg_left h (exp_pos _).le
    _ ≤ _ := by
      rw [mul_sum]
      apply sum_le_sum
      intro i _
      rw [mul_left_comm]
      apply mul_le_mul_of_nonneg_left _ (pos i)
      calc
        _ ≤ exp (-L) * exp (L - loss i) :=
          mul_le_mul_of_nonneg_left (add_one_le_exp _) (exp_pos _).le
        _ = _ := by rw [← exp_add, show -L + (L - loss i) = -loss i by ring]

theorem monomialLaw {J : Type} [Fintype J] (w : I → ℝ) (c : I → J → ℝ)
    (L : ℝ) (pos : ∀ i, 0 ≤ w i) (unit : ∑ i, w i = 1)
    (cheap : ∑ j, ∑ i, w i * c i j ≤ L) :
    exp (-L) ≤ ∑ i, w i * ∏ j, exp (-c i j) := by
  rw [sum_comm] at cheap
  simp only [← mul_sum] at cheap
  have h := commonLaw w (fun i => ∑ j, c i j) L pos unit cheap
  simpa only [← Real.exp_sum, sum_neg_distrib] using h

#print axioms diagonal
#print axioms commonLaw
#print axioms monomialLaw
end Amplify
