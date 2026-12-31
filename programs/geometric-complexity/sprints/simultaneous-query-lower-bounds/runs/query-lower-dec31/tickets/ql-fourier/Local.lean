import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Finite estimates for the sparse normal form, after the interpolant
   has been removed. E is a bound on each mixed or first difference. -/
namespace LocalSign
open Finset

theorem recurrence {ι : Type*} [DecidableEq ι] (z : Finset ι → ℝ)
    (E : ℝ) (hE : 0 ≤ E) (base : z ∅ = 0)
    (step : ∀ S : Finset ι, S.Nonempty →
      (∃ i ∈ S, |z S - z (S.erase i)| ≤ E) ∨
      (∃ i ∈ S, ∃ j ∈ S.erase i,
        |z S - z (S.erase i) - z (S.erase j) + z ((S.erase i).erase j)| ≤ E)) :
    ∀ S, |z S| ≤ 4^S.card * E := by
  intro S
  induction S using Finset.strongInductionOn with
  | _ S ih =>
    rcases S.eq_empty_or_nonempty with empty | nonempty
    · simpa [empty, base] using hE
    let n := S.card - 1
    have sn : S.card = n + 1 := by
      have := Finset.card_pos.mpr nonempty
      unfold n
      omega
    have le : E ≤ 4^n * E := by
      exact le_mul_of_one_le_left hE (one_le_pow₀ (by norm_num))
    have sub : ∀ T, T ⊂ S → - (4^n * E) ≤ z T ∧ z T ≤ 4^n * E := by
      intro T hT
      have less := Finset.card_lt_card hT
      apply abs_le.mp
      apply le_trans (ih T hT)
      exact mul_le_mul_of_nonneg_right (pow_le_pow_right₀ (by norm_num)
        (show T.card ≤ n by omega)) hE
    rw [sn, pow_succ, abs_le]
    rcases step S nonempty with ⟨i, hi, h⟩ | ⟨i, hi, j, hj, h⟩
    · have e := abs_le.mp h
      have u := sub _ (Finset.erase_ssubset hi)
      constructor <;> linarith
    · have e := abs_le.mp h
      have u := sub _ (Finset.erase_ssubset hi)
      have v := sub _ (Finset.erase_ssubset (Finset.mem_of_mem_erase hj))
      have w := sub _ (Finset.ssubset_of_subset_of_ssubset (Finset.erase_ssubset hj).1 (Finset.erase_ssubset hi))
      constructor <;> linarith

/-- A majority of exact zeros bounds each coefficient of an approximating
linear form. The edge identity uses the sign on the varying coordinate. -/
theorem coefficient {X : Type*} [Fintype X] (T : Finset X) (flip : Equiv.Perm X)
    (hT : 2*T.card < Fintype.card X) (W H χ : X → ℝ) (a E : ℝ)
    (unit : ∀ x, |χ x| = 1) (edge : ∀ x, H x - H (flip x) = 2 * a * χ x)
    (outside : ∀ x ∉ T, W x = 0) (approx : ∀ x, |W x - H x| ≤ E) :
    |a| ≤ E := by
  classical
  have ex : ∃ x, x ∉ T ∧ flip x ∉ T := by
    by_contra! h
    have sub : univ ⊆ T ∪ T.map flip.symm.toEmbedding := by
      intro x _
      by_cases hx : x ∈ T
      · exact Finset.mem_union_left _ hx
      · apply Finset.mem_union_right
        rw [Finset.mem_map_equiv, Equiv.symm_symm]
        exact h x hx
    have u := Finset.card_le_card sub
    have v := Finset.card_union_le T (T.map flip.symm.toEmbedding)
    rw [Finset.card_map] at v
    rw [card_univ] at u
    omega
  obtain ⟨x, hx, hf⟩ := ex
  have h0 := approx x
  have h1 := approx (flip x)
  rw [outside x hx, zero_sub, abs_neg] at h0
  rw [outside _ hf, zero_sub, abs_neg] at h1
  have h := abs_sub (H x) (H (flip x))
  rw [edge, abs_mul, unit, mul_one, abs_mul, abs_of_pos (by norm_num : (0:ℝ)<2)] at h
  linarith

#print axioms recurrence
#print axioms coefficient
end LocalSign
