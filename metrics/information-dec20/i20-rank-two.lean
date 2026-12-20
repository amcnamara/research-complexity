import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Algebra.Order.BigOperators.Ring.Finset

namespace RankTwo
open Finset

/-- The normalized coherence multiplier is at most the diagonal mass
whenever a reachable ratio is outside the forbidden open interval. -/
theorem gap {q : ℝ} (hq : 0 < q) (separated : q ≤ 1/2 ∨ 2 ≤ q) :
    (5 : ℝ)/4 ≤ (q + 1/q)/2 := by
  have h : 0 ≤ (2*q-1)*(q-2) := by
    rcases separated with h | h
    · exact mul_nonneg_of_nonpos_of_nonpos (by linarith) (by linarith)
    · exact mul_nonneg (by linarith) (by linarith)
  field_simp
  apply (le_div_iff₀ (mul_pos hq (by norm_num : (0:ℝ) < 2))).mpr
  linarith

/-- At the missing phases, trace pairing of T(S(2)) and E(4). -/
theorem negative :
    let a : ℝ := (2/2 + 2/2)/2
    (4*a)*(1/4) + 2*(5/4)*(-1) + a/4*4 = -(1/2) := by
  norm_num

/-- Bounded signed interpolation on both sides does not amplify
entrywise errors by more than the product of the two L1 norms. -/
theorem extend {ι κ : Type} [Fintype ι] [Fintype κ]
    (a : ι → ℝ) (b : κ → ℝ) (e : ι → κ → ℝ) (δ : ℝ)
    (bound : ∀ i j, |e i j| ≤ δ) :
    |∑ i, ∑ j, a i * (b j * e i j)| ≤
      (∑ i, |a i|) * ((∑ j, |b j|) * δ) := by
  apply le_trans (Finset.abs_sum_le_sum_abs _ _)
  rw [Finset.sum_mul, Finset.sum_mul]
  refine Finset.sum_le_sum ?_
  intro i _
  apply le_trans (Finset.abs_sum_le_sum_abs _ _)
  rw [Finset.mul_sum]
  refine Finset.sum_le_sum ?_
  intro j _
  rw [abs_mul, abs_mul]
  exact mul_le_mul_of_nonneg_left
    (mul_le_mul_of_nonneg_left (bound i j) (abs_nonneg _)) (abs_nonneg _)

#print axioms gap
#print axioms negative
#print axioms extend
end RankTwo
