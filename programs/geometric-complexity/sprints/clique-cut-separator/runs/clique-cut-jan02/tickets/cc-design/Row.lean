import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Two uses of cut nonnegativity for a fixed row of the first child. -/
namespace MemberRow
open Finset

/-- Restrict the singleton miss sum to the positive edges revealing a. -/
theorem findChild {E : Type*} (A : Finset E) (w hb : E → ℝ) (δ ε : ℝ)
    (hw : ∀ e ∈ A, 0 < w e)
    (gap : ∑ e ∈ A, w e * (1-hb e) ≤ δ)
    (small : δ < (∑ e ∈ A, w e) * ε) :
    ∃ e ∈ A, 1-ε ≤ hb e := by
  by_contra! h
  apply (not_le_of_gt small)
  rw [sum_mul]
  refine le_trans ?_ gap
  refine sum_le_sum fun e he => mul_le_mul_of_nonneg_left ?_ (hw e he).le
  linarith [h e he]

/-- I is the finite set of labels other than the revealed label and b.
    U contains every neighbor of b. A missing pair forces a small singleton. -/
theorem manyNeighbors {I : Type*} [Fintype I] [DecidableEq I]
    (n : ℕ) (U : Finset I) (h : I → ℝ) (hb ε : ℝ)
    (he : 0 ≤ ε) (tiny : (Fintype.card I : ℝ) * ε < 1)
    (close : 1-ε ≤ hb) (cap : ∀ i, h i ≤ 1)
    (rest : (n:ℝ) ≤ ∑ i, h i)
    (missing : ∀ i, i ∉ U → 0 ≤ 1-hb-h i) :
    n ≤ U.card := by
  have hsum : (∑ i, h i) ≤ ∑ i : I, ((if i ∈ U then (1:ℝ) else 0) + ε) := by
    refine sum_le_sum fun i _ => ?_
    by_cases hi : i ∈ U
    · rw [if_pos hi]
      linarith [cap i]
    · rw [if_neg hi]
      linarith [missing i hi]
  rw [sum_add_distrib, ← sum_filter, sum_const, sum_const, card_univ,
      nsmul_eq_mul, nsmul_eq_mul, mul_one] at hsum
  have filt : univ.filter (fun i => i ∈ U) = U := by ext; simp
  rw [filt] at hsum
  by_contra! h
  have hi : (U.card:ℝ) + 1 ≤ n := by exact_mod_cast Nat.succ_le_of_lt h
  linarith

/-- An internal triple term of positive weight vanishes at a tie. -/
theorem noHit (w pair rem : ℝ) (hw : 0 < w) (hp : 0 ≤ pair) (hr : 0 ≤ rem)
    (tie : w * pair + rem = 0) : pair = 0 := by
  by_contra hn
  have h := mul_pos hw (lt_of_le_of_ne hp (Ne.symm hn))
  linarith

#print axioms findChild
#print axioms manyNeighbors
#print axioms noHit
end MemberRow
