import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Finite implications in the coded boundary test. -/
open Finset
namespace CodedTrace

/-- Fractional signs still give a nonnegative loss. -/
theorem signLoss (s x y : ℝ)
    (hs : |s| ≤ 1) (hx : |x| ≤ 1) (hy : |y| ≤ 1) :
    0 ≤ (1 + s*x + s*y + x*y) / 4 := by
  have hp (t : ℝ) (h : |t| ≤ 1) : 0 ≤ 1 + t ∧ 0 ≤ 1 - t := by
    rw [abs_le] at h
    constructor <;> linarith
  have pos := mul_nonneg (mul_nonneg (hp s hs).1 (hp x hx).1) (hp y hy).1
  have neg := mul_nonneg (mul_nonneg (hp s hs).2 (hp x hx).2) (hp y hy).2
  linarith only [pos, neg]

/-- A single trace with both signs supplies zero prices on the target. -/
theorem opposite (x y : ℝ) :
    (1 + (1:ℝ)*(-1) + 1*y + (-1)*y) / 4 = 0 ∧
    (1 + (-1:ℝ)*x + (-1)*1 + x*1) / 4 = 0 := by
  constructor <;> ring

/-- A rank witness using at most k different changes only spends the common
set once. The remaining charge is additive over its extra supports. -/
theorem shared {I A : Type*} [DecidableEq I] (base : Finset I)
    (moves : Finset A) (extra : A → Finset I) (k t : ℕ)
    (len : #moves ≤ k) (sz : ∀ a ∈ moves, #(extra a) ≤ t) :
    #(base ∪ moves.biUnion extra) ≤ #base + k*t := by
  apply (card_union_le _ _).trans
  apply Nat.add_le_add_left
  apply card_biUnion_le.trans
  apply (sum_le_sum sz).trans
  rw [sum_const, smul_eq_mul]
  exact Nat.mul_le_mul_right t len

theorem absorb (d k s t : ℝ) (hk : 0 ≤ k)
    (rate : d*t ≤ 1/2) (rank : k ≤ d*(s + k*t)) :
    k ≤ 2*d*s := by
  have step := mul_le_mul_of_nonneg_left rate hk
  linarith only [step, rank]

/-- Annihilation of short changes precludes even a reduction in gap. -/
theorem pressure (cost target gap : ℝ) (support limit : ℕ)
    (zero : support ≤ limit → cost + target = gap)
    (targetZero : 0 ≤ target) (better : gap < cost) :
    limit < support := by
  by_contra! fail
  linarith [zero fail]

/-- Clipping is safe in the dual estimate for a cube section. -/
theorem clip (a z : ℝ) (sign : a = 1 ∨ a = -1) :
    1 - a * min 1 (max (-1) z) ≤ |a-z| := by
  have h1 := le_abs_self (a-z)
  have h2 := neg_le_abs (a-z)
  rcases sign with rfl | rfl <;>
    rcases le_total z (-1) with hz | hz
  · rw [max_eq_left hz, min_eq_right (by norm_num : (-1:ℝ) ≤ 1)]
    linarith
  · rw [max_eq_right hz]
    rcases le_total z 1 with h | h
    · rw [min_eq_right h]
      linarith
    · rw [min_eq_left h]
      linarith
  · rw [max_eq_left hz, min_eq_right (by norm_num : (-1:ℝ) ≤ 1)]
    linarith
  · rw [max_eq_right hz]
    rcases le_total z 1 with h | h
    · rw [min_eq_right h]
      linarith
    · rw [min_eq_left h]
      linarith

#print axioms signLoss
#print axioms opposite
#print axioms shared
#print axioms absorb
#print axioms pressure
#print axioms clip

end CodedTrace
