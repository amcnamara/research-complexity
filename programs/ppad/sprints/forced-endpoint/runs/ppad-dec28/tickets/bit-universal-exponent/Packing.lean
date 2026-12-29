import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Powerset
import Mathlib.Algebra.Order.Chebyshev
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace MixedPacking
open Finset
variable {V : Type} [DecidableEq V]

def above (F : Finset (Finset V)) (w : Finset V → ℝ) (C : Finset V) : ℝ :=
  ∑ e ∈ F, if C ⊆ e then w e else 0

/-- Count a class of tight subsets with a common cap. -/
theorem count (F T : Finset (Finset V)) (w : Finset V → ℝ) (cap : ℝ) (k : ℕ)
    (nn : ∀ e ∈ F, 0 ≤ w e) (small : ∀ e ∈ F, e.card ≤ k)
    (total : ∑ e ∈ F, w e ≤ 1)
    (tight : ∀ C ∈ T, above F w C = cap) :
    (T.card:ℝ) * cap ≤ 2^k := by
  calc
    _ = ∑ C ∈ T, above F w C := by
      rw [sum_congr rfl tight, sum_const, nsmul_eq_mul]
    _ ≤ ∑ e ∈ F, 2^k * w e := by
      unfold above
      rw [sum_comm]
      apply sum_le_sum
      intro e he
      rw [← sum_filter, sum_const, nsmul_eq_mul]
      refine mul_le_mul_of_nonneg_right ?_ (nn e he)
      have hs : T.filter (fun C => C ⊆ e) ⊆ e.powerset :=
        fun _ h => mem_powerset.mpr (mem_filter.mp h).2
      have hle := card_le_card hs
      rw [card_powerset] at hle
      have hb := hle.trans (Nat.pow_le_pow_right (by decide : 0 < 2) (small e he))
      exact_mod_cast hb
    _ ≤ _ := by
      rw [← mul_sum]
      nth_rw 2 [← mul_one ((2:ℝ)^k)]
      exact mul_le_mul_of_nonneg_left total (by positivity)

/-- An independent obstruction measure on witnesses rules out the
possibility that all covering centers are incompatible. -/
theorem agreeing (F T : Finset (Finset V)) (p : Finset V → ℝ) (actual : Finset V)
    (nn : ∀ e ∈ F, 0 ≤ p e) (unit : ∑ e ∈ F, p e = 1)
    (cover : ∀ e ∈ F, ∃ C ∈ T, C ⊆ e)
    (loss : (∑ C ∈ T.filter (fun C => ¬ C ⊆ actual), above F p C) < 1) :
    ∃ C ∈ T, C ⊆ actual := by
  by_contra h
  have eq : T.filter (fun C => ¬ C ⊆ actual) = T :=
    filter_eq_self.mpr fun C hc hs => h ⟨C, hc, hs⟩
  rw [eq] at loss
  apply (not_le.mpr loss)
  rw [← unit]
  unfold above
  rw [sum_comm (s := T)]
  apply sum_le_sum
  intro e he
  obtain ⟨C, hc, hs⟩ := cover e he
  rw [← sum_filter]
  exact single_le_sum (f := fun _ => p e) (fun _ _ => nn e he) (mem_filter.mpr ⟨hc, hs⟩)

/-- Conditioning on a tight command-only center cancels its whole cost.
The numerator is the original measure with both requirements imposed. -/
theorem residual (F : Finset (Finset V)) (w : Finset V → ℝ)
    (C B : Finset V) (cost rem : ℝ)
    (pos : 0 < cost) (tight : above F w C = cost)
    (cap : above F w (C ∪ B) ≤ cost * rem) :
    above (F.filter (fun e => C ⊆ e)) w B / above F w C ≤ rem := by
  rw [tight, div_le_iff₀ pos, mul_comm]
  have eq : above (F.filter (fun e => C ⊆ e)) w B = above F w (C ∪ B) := by
    unfold above
    rw [← sum_filter, filter_filter, ← sum_filter]
    simp only [union_subset_iff]
  rw [eq]
  exact cap

end MixedPacking

#print axioms MixedPacking.count
#print axioms MixedPacking.agreeing
#print axioms MixedPacking.residual
