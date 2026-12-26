import Mathlib.Algebra.BigOperators.Field
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-! Control of one row in the fixed-list counting argument.
A branch contains a conditional probability of a one, a bit marking
membership in this row, and separate continuations after zero and one.
The tree can expose sites outside the row and use their values later. -/

namespace CountMenu
open Real

inductive Reveal where
  | stop
  | step (p : ℝ) (lo : 0 ≤ p) (hi : p ≤ 1) (hit : Bool)
      (zero one : Reveal)

/-- Expected terminal ratio starting from accumulated conditional mass u
and actual occupancy s on this row. -/
noncomputable def ratio : Reveal → ℝ → ℝ → ℝ
  | .stop, u, s => u / (1+s)
  | .step p _ _ hit zero one, u, s =>
    if hit then
      (1-p) * ratio zero (u+p) s + p * ratio one (u+p) (s+1)
    else
      (1-p) * ratio zero u s + p * ratio one u s

noncomputable def potential (u s : ℝ) := 2 + 2 * exp (u/2-s)

theorem drift {p : ℝ} (hp : 0 ≤ p) (u s : ℝ) :
    (1-p) * potential (u+p) s + p * potential (u+p) (s+1) ≤ potential u s := by
  have he : exp (-1) ≤ 1/2 := by
    rw [exp_neg, inv_eq_one_div]
    exact one_div_le_one_div_of_le (by norm_num) (by linarith [add_one_le_exp 1])
  have h : (1-p) + p * exp (-1) ≤ exp (-(p/2)) := by
    linarith [mul_le_mul_of_nonneg_left he hp, add_one_le_exp (-(p/2))]
  unfold potential
  rw [show (u+p)/2-(s+1) = ((u+p)/2-s)+(-1) by ring, exp_add]
  have b := mul_le_mul_of_nonneg_left h (exp_pos ((u+p)/2-s)).le
  rw [← exp_add, show (u+p)/2-s + -(p/2) = u/2-s by ring] at b
  linarith

theorem ratio_bound (tree : Reveal) (u s : ℝ) (hs : 0 ≤ s) :
    ratio tree u s ≤ potential u s := by
  induction tree generalizing u s with
  | stop =>
    simp only [ratio, potential]
    apply (div_le_iff₀ (by linarith : 0 < 1+s)).mpr
    linarith [add_one_le_exp (u/2-s), mul_nonneg (exp_pos (u/2-s)).le hs]
  | step p lo hi hit zero one ih0 ih1 =>
    have hc := sub_nonneg.mpr hi
    cases hit with
    | false =>
      simp only [ratio, Bool.false_eq_true, if_false]
      exact (add_le_add (mul_le_mul_of_nonneg_left (ih0 u s hs) hc)
        (mul_le_mul_of_nonneg_left (ih1 u s hs) lo)).trans (by exact le_of_eq (by ring))
    | true =>
      simp only [ratio, if_true]
      exact (add_le_add (mul_le_mul_of_nonneg_left (ih0 (u+p) s hs) hc)
        (mul_le_mul_of_nonneg_left (ih1 (u+p) (s+1) (by linarith)) lo)).trans
          (drift lo u s)

/-- The occupancy bound (3), uniform even in the shape of the tree. -/
theorem occupancy (tree : Reveal) : ratio tree 0 0 ≤ 4 := by
  have h := ratio_bound tree 0 0 le_rfl
  norm_num [potential] at h
  exact h

#print axioms occupancy

open Finset
variable {I J : Type} [DecidableEq I] [Fintype I] [Fintype J]

noncomputable def weight (A : J → Finset I) (s : J → ℝ) (i : I) :=
  ∑ j, if i ∈ A j then 1 / (1 + s j) else 0

theorem regroup (A : J → Finset I) (s : J → ℝ) (p : I → ℝ) :
    ∑ i, p i * weight A s i = ∑ j, (∑ i ∈ A j, p i) / (1+s j) := by
  simp only [weight, mul_sum, mul_ite, mul_one_div, mul_zero]
  rw [sum_comm]
  apply sum_congr rfl
  intro j _
  rw [← sum_filter, ← sum_div]
  simp

/-- Pointwise part of (4). Z is the negative set. s can be any
nonnegative row occupancy vector. No disjointness is assumed. -/
theorem cover (A : J → Finset I) (s : J → ℝ) (p : I → ℝ) (Z : Finset I)
    (hs : ∀ j, 0 ≤ s j) (hp : ∀ i, p i ∈ Set.Icc (0 : ℝ) 1)
    {τ r : ℝ} (ht : 0 < τ)
    (hr : ((Z.filter fun i => weight A s i < τ).card : ℝ) ≤ r) :
    ∑ i ∈ Z, p i ≤ r + (∑ j, (∑ i ∈ A j, p i) / (1+s j)) / τ := by
  have hw (i : I) : 0 ≤ weight A s i := by
    unfold weight
    apply sum_nonneg
    intro j _
    split
    · exact div_nonneg zero_le_one (by linarith [hs j])
    · exact le_rfl
  have hn (i : I) := mul_nonneg (hp i).1 (hw i)
  have h (i : I) :
      p i ≤ (if weight A s i < τ then (1 : ℝ) else 0) + p i * weight A s i / τ := by
    split
    · exact (hp i).2.trans (le_add_of_nonneg_right (div_nonneg (hn i) ht.le))
    next h' =>
      rw [zero_add, le_div_iff₀ ht]
      exact mul_le_mul_of_nonneg_left (not_lt.mp h') (hp i).1
  have a := sum_le_sum (s := Z) (fun i _ => h i)
  rw [sum_add_distrib, ← sum_filter, sum_const, nsmul_eq_mul, mul_one, ← sum_div] at a
  rw [← regroup]
  exact a.trans (add_le_add hr (div_le_div_of_nonneg_right
    (sum_le_sum_of_subset_of_nonneg (subset_univ Z) (fun i _ _ => hn i)) ht.le))

#print axioms cover
end CountMenu
