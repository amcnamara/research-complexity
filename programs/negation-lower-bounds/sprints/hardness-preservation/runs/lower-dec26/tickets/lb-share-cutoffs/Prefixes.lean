import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.Data.Finset.Max
import Mathlib.Algebra.BigOperators.Module
import Mathlib.Tactic.Linarith

namespace PrefixTable
open Finset

/-- Use only the currently fractional pieces as I. When they outnumber
the statistics, one can freeze another while preserving every statistic. -/
theorem freeze {I J : Type*} [Fintype I] [Fintype J]
    (v : I → J → ℚ) (x : I → ℚ)
    (lo : ∀ i, 0 < x i) (hi : ∀ i, x i < 1)
    (many : Fintype.card J < Fintype.card I) :
    ∃ y : I → ℚ, (∀ i, 0 ≤ y i ∧ y i ≤ 1) ∧
      (∑ i, y i • v i) = ∑ i, x i • v i ∧
      (∃ i, y i = 0 ∨ y i = 1) := by
  classical
  have dep : ¬LinearIndependent ℚ v := by
    intro lin
    have b := lin.fintype_card_le_finrank
    rw [Module.finrank_pi] at b
    exact (not_le.mpr many) b
  rw [Fintype.linearIndependent_iff] at dep
  push_neg at dep
  obtain ⟨g, zero, j, gj⟩ := dep
  let t (i : I) : ℚ := if 0 < g i then (1-x i)/g i else x i/(-g i)
  let s := univ.filter (fun i => g i ≠ 0)
  have mem (i) : i ∈ s ↔ g i ≠ 0 := by simp [s]
  obtain ⟨k, hk, best⟩ := exists_min_image s t ⟨j, (mem j).mpr gj⟩
  have nk := (mem k).mp hk
  have pos : 0 < t k := by
    unfold t
    split
    · exact div_pos (sub_pos.mpr (hi k)) (by assumption)
    · rename_i notpos
      exact div_pos (lo k) (neg_pos.mpr (lt_of_le_of_ne (le_of_not_gt notpos) nk))
  refine ⟨fun i => x i + t k * g i, ?_, ?_, k, ?_⟩
  · intro i
    dsimp only
    rcases lt_trichotomy (g i) 0 with neg | z | plus
    · have b := best i ((mem i).mpr neg.ne)
      rw [show t i = x i / (-g i) from if_neg (not_lt.mpr neg.le)] at b
      have c := (le_div_iff₀ (neg_pos.mpr neg)).mp b
      constructor
      · linarith
      · linarith [mul_neg_of_pos_of_neg pos neg, hi i]
    · simp [z, (lo i).le, (hi i).le]
    · have b := best i ((mem i).mpr plus.ne')
      have eq : t i = (1-x i)/g i := if_pos plus
      rw [eq] at b
      have c := (le_div_iff₀ plus).mp b
      constructor
      · linarith [mul_pos pos plus, lo i]
      · linarith
  · simp only [add_smul, mul_smul, sum_add_distrib, ← smul_sum, zero, smul_zero, add_zero]
  · dsimp only
    by_cases h : 0 < g k
    · right
      have eq : t k = (1-x k)/g k := if_pos h
      rw [eq, div_mul_cancel₀ _ nk]
      linarith
    · left
      have eq : t k = x k/(-g k) := if_neg h
      have v' := div_mul_cancel₀ (x k) (neg_ne_zero.mpr nk)
      rw [eq]
      linarith

#print axioms freeze
end PrefixTable
