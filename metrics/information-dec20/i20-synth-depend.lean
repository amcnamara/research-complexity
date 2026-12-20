import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

/-! Input h j is the averaged single-site entropy with j additional
unrevealed coordinates. The random-permutation chain rule supplying this
profile and its monotonicity are external. -/
namespace PinnedEntropy
open Finset

noncomputable def mean (h : ℕ → ℝ) (m : ℕ) := (∑ i ∈ range m, h i) / (m : ℝ)

theorem step (h : ℕ → ℝ) (mono : Monotone h) {m : ℕ} (hm : 0 < m) :
    h (m-1) - mean h m ≤ 2 * (mean h (2*m) - mean h m) := by
  have htail : (m : ℝ) * h (m-1) ≤ ∑ i ∈ range m, h (m+i) := by
    calc
      _ = ∑ _i ∈ range m, h (m-1) := by simp
      _ ≤ _ := sum_le_sum fun i _ => mono (by omega)
  have pos : 0 < (m : ℝ) := Nat.cast_pos.mpr hm
  have first : mean h m * (m : ℝ) = ∑ i ∈ range m, h i :=
    div_mul_cancel₀ _ pos.ne'
  have both : mean h (2*m) * ((m : ℝ) + m) =
      (∑ i ∈ range m, h i) + ∑ i ∈ range m, h (m+i) := by
    rw [mean, two_mul, Nat.cast_add, div_mul_cancel₀ _ (add_pos pos pos).ne',
        sum_range_add]
  apply le_of_mul_le_mul_right _ pos
  linarith only [htail, first, both]

theorem select_scale (h : ℕ → ℝ) (mono : Monotone h)
    (B : ℝ) (bounds : ∀ i, 0 ≤ h i ∧ h i ≤ B)
    (m L : ℕ) (hm : 0 < m) :
    ∃ j ≤ L, h (2^j*m-1) - mean h (2^j*m) ≤ 2*B/((L:ℝ)+1) := by
  let a (j : ℕ) := mean h (2^j*m)
  have lo : 0 ≤ a 0 := div_nonneg (sum_nonneg fun i _ => (bounds i).1)
    (Nat.cast_nonneg _)
  have hi : a (L+1) ≤ B := by
    apply (div_le_iff₀ (Nat.cast_pos.mpr (Nat.mul_pos
      (pow_pos (by decide : 0 < (2:ℕ)) (L+1)) hm))).mpr
    calc
      _ ≤ ∑ _i ∈ range (2^(L+1)*m), B := sum_le_sum fun i _ => (bounds i).2
      _ = _ := by simp [mul_comm]
  by_contra! all
  have inc (j : ℕ) (hj : j ≤ L) : B/((L:ℝ)+1) < a (j+1) - a j := by
    have hs := step h mono (Nat.mul_pos (pow_pos (by decide : 0 < (2:ℕ)) j) hm)
    have eq : a (j+1) = mean h (2*(2^j*m)) := by
      simp only [a, pow_succ', mul_assoc]
    rw [eq]
    have bad := all j hj
    rw [mul_div_assoc] at bad
    unfold a
    linarith only [hs, bad]
  have gap := sum_lt_sum_of_nonempty (show (range L.succ).Nonempty from ⟨0, mem_range.mpr (Nat.succ_pos _)⟩)
    (fun j hj => inc j (Nat.le_of_lt_succ (mem_range.mp hj)))
  rw [sum_range_sub, sum_const, card_range, nsmul_eq_mul, Nat.cast_succ,
      mul_div_cancel₀ _ (by positivity)] at gap
  linarith

theorem harmonic (h : ℕ → ℝ) {m : ℕ} (hm : 0 < m) :
    (h m - mean h (m+1)) / (m : ℝ) = mean h (m+1) - mean h m := by
  have pos : 0 < (m : ℝ) := Nat.cast_pos.mpr hm
  unfold mean
  rw [sum_range_succ, Nat.cast_add, Nat.cast_one]
  field_simp
  ring

#print axioms harmonic
#print axioms step
#print axioms select_scale
end PinnedEntropy
