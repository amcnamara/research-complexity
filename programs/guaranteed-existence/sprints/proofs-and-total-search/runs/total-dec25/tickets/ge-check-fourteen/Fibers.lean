import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Real.Basic
import Mathlib.Tactic

/-! The optional link and the interval test both leave alternating sums on
cubes. For the latter, fix all marks off the first-hit set. A suffix
open up to the sink forces its endpoint to be marked. -/

namespace SignedFiber
open Finset

variable {I J : Type*}

theorem free (D : Finset I) (t : ℕ) :
    (∑ H ∈ D.powerset, (-1:ℝ)^(t+H.card)) =
      (-1:ℝ)^t * 0^D.card := by
  simp only [pow_add, ← mul_sum]
  have h := prod_one_add (f := fun _ : I => (-1:ℝ)) D
  simp only [prod_const, add_neg_cancel] at h
  rw [h]

theorem forced [DecidableEq I] (D F : Finset I) (inc : F ⊆ D) :
    |∑ H ∈ D.powerset, if F ⊆ H then (-1:ℝ)^H.card else 0| ≤ 1 := by
  let g := fun i => if i ∈ F then (0:ℝ) else 1
  have he : (∑ H ∈ D.powerset, if F ⊆ H then (-1:ℝ)^H.card else 0) =
      ∏ i ∈ D, ((-1:ℝ) + g i) := by
    rw [prod_add]
    refine sum_congr rfl fun H _ => ?_
    rw [prod_const]
    by_cases h : F ⊆ H
    · have h1 : (∏ i ∈ D \ H, g i) = 1 := by
        refine prod_eq_one fun i hi => ?_
        exact if_neg (fun hF => (mem_sdiff.mp hi).2 (h hF))
      rw [if_pos h, h1, mul_one]
    · obtain ⟨v, hv, hv'⟩ := not_subset.mp h
      have h0 : (∏ i ∈ D \ H, g i) = 0 := by
        exact prod_eq_zero (mem_sdiff.mpr ⟨inc hv, hv'⟩) (if_pos hv)
      rw [if_neg h, h0, mul_zero]
  rw [he, abs_prod]
  apply prod_le_one (fun _ _ => abs_nonneg _)
  intro i _
  by_cases h : i ∈ F <;> norm_num [g, h]

theorem lastHit [DecidableEq I] [DecidableEq J] (D F : Finset I) (inc : F ⊆ D)
    (q : Finset I → Finset J) (i : J)
    (mono : ∀ H ⊆ D, q D ⊆ q H)
    (last : ∀ H ⊆ D, ∀ j ∈ q H, j ∈ q D ∨ ∃ v ∈ F, v ∉ H)
    (other : ∀ H ⊆ D, ∀ v ∈ F, v ∉ H → ∃ j ∈ q H, j ≠ i) :
    |∑ H ∈ D.powerset, if q H = {i} then (-1:ℝ)^H.card else 0| ≤ 1 := by
  have iff : ∀ H ⊆ D, q H = {i} ↔ q D = {i} ∧ F ⊆ H := by
    intro H hH
    by_cases hf : F ⊆ H
    · have hh : q H = q D := by
        apply Subset.antisymm _ (mono H hH)
        intro j hj
        rcases last H hH j hj with ok | ⟨v, hv, nv⟩
        · exact ok
        · exact (nv (hf hv)).elim
      simp [hh, hf]
    · obtain ⟨v, hv, nv⟩ := not_subset.mp hf
      obtain ⟨j, hj, ne⟩ := other H hH v hv nv
      have hq : q H ≠ {i} := fun e => ne (mem_singleton.mp (e ▸ hj))
      simp [hf, hq]
  by_cases hi : q D = {i}
  · refine le_trans (le_of_eq (congrArg abs ?_)) (forced D F inc)
    refine sum_congr rfl fun H hH => ?_
    by_cases hf : F ⊆ H
    · exact (if_pos ((iff H (mem_powerset.mp hH)).mpr ⟨hi, hf⟩)).trans (if_pos hf).symm
    · rw [if_neg hf, if_neg (fun e => hf ((iff H (mem_powerset.mp hH)).mp e).2)]
  · rw [sum_eq_zero, abs_zero]
    · norm_num
    · intro H hH
      exact if_neg fun e => hi ((iff H (mem_powerset.mp hH)).mp e).1

theorem outer (R : Finset I) (v : Finset I → ℝ) (n k : ℕ)
    (size : n + R.card ≤ k) (bound : ∀ H ∈ R.powerset, |v H| ≤ 1) :
    |∑ H ∈ R.powerset, v H| * 2^n ≤ 2^k := by
  have h : |∑ H ∈ R.powerset, v H| ≤ (2:ℝ)^R.card := by
    refine ((abs_sum_le_sum_abs _ _).trans (sum_le_sum bound)).trans ?_
    simp [card_powerset]
  calc
    _ ≤ (2:ℝ)^R.card * 2^n := mul_le_mul_of_nonneg_right h (by positivity)
    _ = (2:ℝ)^(n+R.card) := by rw [pow_add, mul_comm]
    _ ≤ _ := pow_le_pow_right₀ (by norm_num) size

#print axioms free
#print axioms forced
#print axioms lastHit
#print axioms outer

end SignedFiber
