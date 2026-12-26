import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

import Mathlib.Tactic.Positivity

/- The marked set controls individual pivots. It may fail to certify
   the entire transcript. Bound a sparse simultaneous update by attempted
   pivots and pairs of attempted updates. -/
namespace SparseSteps
open Finset
open scoped Classical

variable {E T Ω : Type} [Fintype E]
abbrev Word (E : Type) := E → Bool

noncomputable def cost (p : Prop) : ℝ := if p then 1 else 0

theorem nonneg (p : Prop) : 0 ≤ cost p := by
  unfold cost
  split <;> norm_num

noncomputable def flip (x : Word E) (i : E) : Word E :=
  fun j => if j = i then !(x j) else x j

def single (run : Word E → T) (x : Word E) (A : E → Prop) (i : E) :=
  A i ∧ run x ≠ run (flip x i)

def pair (A : E → Prop) (i j : E) := i ≠ j ∧ A i ∧ A j

theorem charge (run : Word E → T) (x y : Word E) (A : E → Prop)
    (attempt : ∀ i, y i ≠ x i → A i) :
    cost (run x ≠ run y) ≤
      (∑ i, cost (single run x A i)) + ∑ i, ∑ j, cost (pair A i j) := by
  have s (i : E) (_ : i ∈ (univ : Finset E)) := nonneg (single run x A i)
  have p (i j : E) (_ : j ∈ (univ : Finset E)) := nonneg (pair A i j)
  have q (i : E) (_ : i ∈ (univ : Finset E)) := sum_nonneg (p i)
  by_cases changed : run x ≠ run y
  · have diff : ∃ i, y i ≠ x i := by
      by_contra! h
      exact changed (congrArg run (funext h).symm)
    obtain ⟨i, hi⟩ := diff
    by_cases other : ∃ j, i ≠ j ∧ y j ≠ x j
    · obtain ⟨j, ne, hj⟩ := other
      have yes : pair A i j := ⟨ne, attempt i hi, attempt j hj⟩
      have one := (single_le_sum (p i) (mem_univ j)).trans (single_le_sum q (mem_univ i))
      have two := le_add_of_nonneg_left (a := ∑ i, ∑ j, cost (pair A i j)) (sum_nonneg s)
      simpa only [cost, if_pos yes, if_pos changed] using one.trans two
    · push_neg at other
      have eq : y = flip x i := by
        funext j
        by_cases h : j = i
        · subst j
          cases a : x i <;> cases b : y i <;> simp [a,b,flip] at hi ⊢
        · simpa only [flip, if_neg h] using other j (Ne.symm h)
      have yes : single run x A i := ⟨attempt i hi, eq ▸ changed⟩
      have one := single_le_sum s (mem_univ i)
      have two := le_add_of_nonneg_right (a := ∑ i, cost (single run x A i)) (sum_nonneg q)
      simpa only [cost, if_pos yes, if_pos changed] using one.trans two
  · rw [cost, if_neg changed]
    exact add_nonneg (sum_nonneg s) (sum_nonneg q)

-- Input probabilities and attempt probabilities enter only via the
-- two marginal estimates. A counts even attempts that change nothing.
theorem batch [Fintype Ω] (run : Word E → T)
    (x y : Ω → Word E) (A : Ω → E → Prop) (mass : Ω → ℝ)
    (mn : ∀ w, 0 ≤ mass w) (attempt : ∀ w i, y w i ≠ x w i → A w i)
    (h : ℝ) (piv : E → ℝ)
    (first : ∀ i, ∑ w, mass w * cost (single run (x w) (A w) i) ≤ h * piv i)
    (second : ∀ i j, ∑ w, mass w * cost (pair (A w) i j) ≤ h^2) :
    (∑ w, mass w * cost (run (x w) ≠ run (y w))) ≤
      h * ∑ i, piv i + (Fintype.card E : ℝ)^2 * h^2 := by
  have one := sum_le_sum (s := univ) fun i _ => first i
  have two := sum_le_sum (s := univ) fun i _ =>
    sum_le_sum (s := univ) fun j _ => second i j
  have pt := sum_le_sum (s := univ) fun w _ =>
    mul_le_mul_of_nonneg_left (charge run (x w) (y w) (A w) (attempt w)) (mn w)
  simp only [mul_add, mul_sum, sum_add_distrib] at pt
  rw [sum_comm, ← mul_sum] at one
  simp only [sum_const, card_univ, nsmul_eq_mul] at two
  suffices move : (∑ w, ∑ i, ∑ j, mass w * cost (pair (A w) i j)) ≤
      (Fintype.card E : ℝ)^2 * h^2 from pt.trans (add_le_add one move)
  rw [sum_comm]
  simp_rw [sum_comm (s := univ) (t := univ)
    (f := fun (w : Ω) (j : E) => mass w * cost (pair (A w) _ j))]
  linarith only [two]

theorem chain (z : ℕ → T) (n : ℕ) :
    cost (z 0 ≠ z n) ≤ ∑ i ∈ range n, cost (z i ≠ z (i+1)) := by
  induction n with
  | zero => simp [cost]
  | succ n ih =>
    rw [sum_range_succ]
    by_cases h : z n = z (n + 1)
    · rw [← h]
      exact ih.trans (le_add_of_nonneg_right (nonneg _))
    have lo := (nonneg _).trans ih
    have hi : cost (z 0 ≠ z (n + 1)) ≤ 1 := by unfold cost; split <;> norm_num
    rw [show cost (z n ≠ z (n+1)) = 1 by exact if_pos h]
    exact hi.trans (le_add_of_nonneg_left lo)

#print axioms charge
#print axioms batch
#print axioms chain
end SparseSteps
