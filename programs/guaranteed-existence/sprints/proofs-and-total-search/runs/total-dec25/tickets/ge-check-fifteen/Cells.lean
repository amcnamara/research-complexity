import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Real.Basic
import Mathlib.Tactic

/-! Optional-edge cancellation in (17). A present-edge cone part
contributes one signed score for each exact optional support. -/

namespace MixedDifference
open Finset

variable {E F : Type*} [DecidableEq E]

theorem upperSum (N J : Finset E) (inc : J ⊆ N) :
    (∑ B ∈ N.powerset, if J ⊆ B then (-1:ℝ)^B.card else 0) =
      if J = N then (-1:ℝ)^N.card else 0 := by
  let g := fun i => if i ∈ J then (0:ℝ) else 1
  have he : (∑ B ∈ N.powerset, if J ⊆ B then (-1:ℝ)^B.card else 0) =
      ∏ i ∈ N, ((-1:ℝ) + g i) := by
    rw [prod_add]
    refine sum_congr rfl fun B _ => ?_
    rw [prod_const]
    by_cases h : J ⊆ B
    · have h1 : (∏ i ∈ N \ B, g i) = 1 := by
        refine prod_eq_one fun i hi => ?_
        exact if_neg (fun ih => (mem_sdiff.mp hi).2 (h ih))
      rw [if_pos h, h1, mul_one]
    · obtain ⟨v, hv, hv'⟩ := not_subset.mp h
      have h0 : (∏ i ∈ N \ B, g i) = 0 :=
        prod_eq_zero (mem_sdiff.mpr ⟨inc hv, hv'⟩) (if_pos hv)
      rw [if_neg h, h0, mul_zero]
  rw [he]
  by_cases h : J = N
  · rw [if_pos h, ← prod_const]
    refine prod_congr rfl fun i hi => ?_
    simp [g, h, hi]
  · obtain ⟨v, hv, hv'⟩ := not_subset.mp (show ¬ N ⊆ J from
      fun h' => h (Subset.antisymm inc h'))
    rw [if_neg h]
    exact prod_eq_zero hv (by simp [g, hv'])

theorem extract (N : Finset E) (H v : Finset E → ℝ)
    (partition : ∀ B ∈ N.powerset,
      H B = ∑ J ∈ N.powerset, if J ⊆ B then v J else 0) :
    ∑ B ∈ N.powerset, (-1:ℝ)^B.card * H B = (-1:ℝ)^N.card * v N := by
  calc
    _ = ∑ B ∈ N.powerset, ∑ J ∈ N.powerset,
        (if J ⊆ B then (-1:ℝ)^B.card else 0) * v J := by
      refine sum_congr rfl fun B hB => ?_
      rw [partition B hB, mul_sum]
      refine sum_congr rfl fun J _ => ?_
      by_cases h : J ⊆ B <;> simp [h]
    _ = ∑ J ∈ N.powerset, (if J = N then (-1:ℝ)^N.card else 0) * v J := by
      rw [sum_comm]
      refine sum_congr rfl fun J hJ => ?_
      rw [← sum_mul, upperSum N J (mem_powerset.mp hJ)]
    _ = _ := by simp [ite_mul]

theorem bound (N : Finset E) (H : Finset E → ℝ) (cells : Finset F)
    (score : Finset E → F → ℝ) (m : ℕ)
    (partition : ∀ B ∈ N.powerset, H B = ∑ J ∈ N.powerset,
      if J ⊆ B then ∑ f ∈ cells, score J f else 0)
    (unit : ∀ f ∈ cells, |score N f| ≤ 1)
    (size : cells.card ≤ 16^m) :
    |∑ B ∈ N.powerset, (-1:ℝ)^B.card * H B| ≤ 16^m := by
  rw [extract N H (fun J => ∑ f ∈ cells, score J f) partition, abs_mul,
    abs_pow, abs_neg, abs_one, one_pow, one_mul]
  refine ((abs_sum_le_sum_abs _ _).trans (sum_le_sum unit)).trans ?_
  simp only [sum_const, nsmul_eq_mul, mul_one]
  exact_mod_cast size

theorem faceBudget (tops d m : ℕ) (ht : tops ≤ 2^d) (hd : d+2 ≤ 2*m) :
    tops * 2^(d+1) ≤ 16^m := by
  calc
    _ ≤ 2^d * 2^(d+1) := Nat.mul_le_mul_right _ ht
    _ = 2^(d+(d+1)) := (pow_add _ _ _).symm
    _ ≤ 2^(4*m) := Nat.pow_le_pow_right (by decide) (by omega)
    _ = 16^m := by rw [pow_mul]; norm_num

#print axioms upperSum
#print axioms extract
#print axioms bound
#print axioms faceBudget

end MixedDifference
