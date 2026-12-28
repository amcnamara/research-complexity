import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/- Finite inequalities for separating Boolean vectors by count thresholds. -/
namespace MovingThresholds
open Finset

-- j counts positions of disagreement with multiplicity.
theorem single (j : ℕ) :
    (j : ℝ) - j * ((j : ℝ) - 1) ≤ if j = 1 then (1:ℝ) else 0 := by
  by_cases hj : j = 1
  · simp [hj]
  rw [if_neg hj]
  rcases Nat.eq_zero_or_pos j with h|h
  · simp [h]
  have h2 : (2:ℝ) ≤ j := by exact_mod_cast (show 2 ≤ j by omega)
  nlinarith

-- t = D p, c is the second factorial moment, v bounds the
-- chance of a large deviation of the first marked count.
theorem goodMass (t c v w : ℝ) (lo : 1/8 ≤ t) (hi : t ≤ 1/4)
    (pair : c ≤ t*t + t/4) (dev : v ≤ 1/32)
    (retain : t - c - v ≤ w) : 1/32 ≤ w := by
  nlinarith

-- A singleton disagreement in two zero-one lists forces counts r and s
-- separated by one. Here u and v count the two directions of disagreement.
theorem hit (r s u v D : ℕ) (eqn : r + v = s + u)
    (one : u+v = 1) (bd : r ≤ D) (bd' : s ≤ D) :
    ∃ t, 1 ≤ t ∧ t ≤ D ∧ r ≤ t ∧ t ≤ r+1 ∧ (t ≤ r ↔ ¬ t ≤ s) := by
  exact ⟨max r s, by omega⟩

-- An event of mass w is covered by at most 10d threshold events.
theorem threshold (d w : ℝ) (hd : 0 < d) (hw : 1/32 ≤ w)
    (T : Finset ℕ) (f : ℕ → ℝ) (num : (T.card:ℝ) ≤ 10*d)
    (cover : w ≤ ∑ t ∈ T, f t) :
    ∃ t ∈ T, 1/320 ≤ d * f t := by
  have pos : 0 < ∑ t ∈ T, f t := by linarith
  have ne : T.Nonempty := by
    by_contra empty
    rw [not_nonempty_iff_eq_empty.mp empty, sum_empty] at pos
    exact (lt_irrefl _) pos
  by_contra no
  have h : ∀ t ∈ T, d * f t < 1/320 := by
    intro t ht
    exact lt_of_not_ge (fun hh => no ⟨t, ht, hh⟩)
  have hsum : (∑ t ∈ T, d * f t) < ∑ _t ∈ T, (1:ℝ)/320 :=
    sum_lt_sum (fun t ht => (h t ht).le) (ne.imp fun t ht => ⟨ht, h t ht⟩)
  rw [← mul_sum, sum_const, nsmul_eq_mul] at hsum
  linarith [mul_le_mul_of_nonneg_left (hw.trans cover) hd.le]

-- Charge all later logarithms against a shrinking potential.
theorem budget (b u v : ℝ) (large : 32 ≤ u)
    (present : b ≤ u) (step : v ≤ u/2+8) :
    v ≤ 3*u/4 ∧ b + 4*v ≤ 4*u := by
  constructor <;> linarith

#print axioms single
#print axioms goodMass
#print axioms hit
#print axioms threshold
#print axioms budget
end MovingThresholds
