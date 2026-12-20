import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace RankedAmplitude
open Finset

/-- A summable error over the losing ranks. -/
theorem tail (n : ℕ) :
    (∑ i ∈ range n, 1 / ((i:ℝ)+1)^2) ≤ 2 - 2 / ((n:ℝ)+1) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ, Nat.cast_succ]
    have h : 1 / ((n:ℝ)+1)^2 ≤ 2 / (n+1:ℝ) - 2 / (n+1+1:ℝ) := by
      have hn : 0 ≤ (n:ℝ) := Nat.cast_nonneg _
      have ha : 0 < (n:ℝ) + 1 := by linarith
      have hb : 0 < (n:ℝ) + 1 + 1 := by linarith
      field_simp
      rw [div_le_div_iff₀ (pow_pos ha 2) (mul_pos ha hb)]
      nlinarith
    linarith

/-- Uniform relative control from an absolute scalar approximation
and the rank-dependent attenuation. -/
theorem combine (n : ℕ) (err : ℕ → ℝ) (H eps δ : ℝ)
    (hH : 0 ≤ H) (hδ : 0 ≤ δ)
    (h : ∀ i ∈ range n, err i ≤ 2 * H * δ * (1 / ((i:ℝ)+1)^2))
    (budget : 4*δ ≤ eps) :
    (∑ i ∈ range n, err i) ≤ H * eps := by
  have hs := sum_le_sum h
  rw [← mul_sum] at hs
  have nonneg : 0 ≤ 2*H*δ := mul_nonneg (by linarith) hδ
  have aux : 0 < (n:ℝ) + 1 := by linarith [Nat.cast_nonneg (α := ℝ) n]
  have ht : (∑ i ∈ range n, 1 / ((i:ℝ)+1)^2) ≤ 2 :=
    (tail n).trans (sub_le_self _ (div_nonneg (by norm_num) aux.le))
  exact hs.trans ((mul_le_mul_of_nonneg_left ht nonneg).trans (by nlinarith))

/-- Squared tail of the coefficients below a cutoff. -/
theorem small {I : Type} (S : Finset I) (a : I → ℝ) (L t : ℝ)
    (ht : 0 ≤ t) (h : ∀ i ∈ S, a i ≤ t)
    (budget : ∑ i ∈ S, a i ≤ L) (ha : ∀ i ∈ S, 0 ≤ a i) :
    ∑ i ∈ S, (a i)^2 ≤ t * L := by
  have hs : ∑ i ∈ S, (a i)^2 ≤ ∑ i ∈ S, t * a i := by
    apply sum_le_sum
    intro i hi
    rw [pow_two]
    exact mul_le_mul_of_nonneg_right (h i hi) (ha i hi)
  rw [← mul_sum] at hs
  exact hs.trans (mul_le_mul_of_nonneg_left budget ht)

#print axioms tail
#print axioms combine
#print axioms small
end RankedAmplitude
