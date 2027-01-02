import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! The mask loss and budget at each step come from a single feasible
functional. The final test has no next masks. -/
namespace CliqueCutReview
open Finset

variable {I : Type*} [Fintype I] [DecidableEq I]

noncomputable def mass (w : I → ℝ) (R : Finset I) : ℝ :=
  ∑ i, if i ∈ R then w i else 0

/-- A loss bound on old masks and a stronger one on survivors imply
a quantitative contraction. No lower bound on the weight of one mask. -/
theorem contraction (w loss : I → ℝ) (R S : Finset I) (δ : ℝ)
    (nonneg : ∀ i, 0 ≤ w i) (unit : ∑ i, w i = 1) (hd : 0 < δ)
    (sub : S ⊆ R)
    (raw : ∀ i, -(1:ℝ)/8 ≤ loss i)
    (old : ∀ i ∉ R, -δ/64 ≤ loss i)
    (survive : ∀ i ∈ S, (1:ℝ)/8 ≤ loss i)
    (low : ∑ i, w i * loss i ≤ -δ + δ/64) :
    2 * mass w S + 31/4 * δ ≤ mass w R := by
  have step : ∀ i, 2 * (if i ∈ S then w i else 0) - (if i ∈ R then w i else 0)
      ≤ 8 * (w i * loss i) + δ/8 * w i := by
    intro i
    have wi := nonneg i
    have h := mul_nonneg hd.le wi
    by_cases hs : i ∈ S
    · rw [if_pos hs, if_pos (sub hs)]
      linarith [mul_le_mul_of_nonneg_left (survive i hs) wi]
    rw [if_neg hs]
    by_cases hr : i ∈ R
    · rw [if_pos hr]
      linarith [mul_le_mul_of_nonneg_left (raw i) wi]
    rw [if_neg hr]
    linarith [mul_le_mul_of_nonneg_left (old i hr) wi]
  have h := sum_le_sum (s := univ) (fun i _ => step i)
  rw [sum_sub_distrib, sum_add_distrib, ← mul_sum, ← mul_sum, ← mul_sum, unit] at h
  unfold mass
  linarith

/-- For a surviving mask, the rounded center estimate forces the
loss bound used in the contraction. q is the centered second moment. -/
theorem survivor (l q score : ℝ) (hl : 0 < l)
    (estimate : score ≤ 8*l*(q + 6/100)) (outside : 8*l < score) :
    (1:ℝ)/8 ≤ q/2 - 1/8 := by
  have h : 8*l * 1 < 8*l * (q + 6/100) := by simpa using outside.trans_le estimate
  have hq := lt_of_mul_lt_mul_left h (by linarith : 0 ≤ 8*l)
  linarith

/-- T retained centers and a failed last query cannot coexist.
The final step uses S = ∅ so its survivor hypothesis is vacuous. -/
theorem finalTest (w : I → ℝ) (R : ℕ → Finset I) (loss : ℕ → I → ℝ) (δ : ℝ) (T : ℕ)
    (nonneg : ∀ i, 0 ≤ w i) (unit : ∑ i, w i = 1) (hd : 0 < δ)
    (start : R 0 = univ) (stop : R (T+1) = ∅) (small : ((1:ℝ)/2)^T ≤ δ/4)
    (sub : ∀ j ≤ T, R (j+1) ⊆ R j)
    (raw : ∀ j ≤ T, ∀ i, -(1:ℝ)/8 ≤ loss j i)
    (old : ∀ j ≤ T, ∀ i ∉ R j, -δ/64 ≤ loss j i)
    (survive : ∀ j < T, ∀ i ∈ R (j+1), (1:ℝ)/8 ≤ loss j i)
    (low : ∀ j ≤ T, ∑ i, w i * loss j i ≤ -δ + δ/64) : False := by
  have step (j : ℕ) (hj : j ≤ T) :
      2 * mass w (R (j+1)) + 31/4 * δ ≤ mass w (R j) := by
    apply contraction w (loss j) _ _ δ nonneg unit hd (sub j hj)
      (raw j hj) (old j hj) _ (low j hj)
    rcases hj.eq_or_lt with e | lt
    · subst j
      simp [stop]
    exact survive j lt
  have bound (j : ℕ) (hj : j ≤ T) : mass w (R j) ≤ ((1:ℝ)/2)^j := by
    induction j with
    | zero => simp [mass, start, unit]
    | succ j ih =>
      have le := Nat.le_of_succ_le hj
      rw [pow_succ]
      linarith [ih le, step j le]
  have last := step T le_rfl
  have zero : mass w (R (T+1)) = 0 := by simp [stop, mass]
  linarith [bound T le_rfl]

#print axioms contraction
#print axioms survivor
#print axioms finalTest

end CliqueCutReview
