import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Finset

namespace HiddenGroups

variable {I : Type*} [Fintype I] [DecidableEq I]

def sign (x : I → Bool) (i : I) : ℝ := if x i then -1 else 1

def flip (i : I) (x : I → Bool) (j : I) : Bool := if j = i then !(x j) else x j

omit [Fintype I] in
theorem twice (i : I) (x : I → Bool) : flip i (flip i x) = x := by
  ext j
  by_cases h : j = i <;> simp [flip, h]

/-- Averaging public signs tests equality on a completely unrestricted alphabet. -/
theorem matchSign (i j : I) :
    ∑ x : I → Bool, sign x i * sign x j =
      if i = j then (Fintype.card (I → Bool) : ℝ) else 0 := by
  by_cases h : i = j
  · subst j
    have square (x : I → Bool) : sign x i * sign x i = 1 := by
      cases hi : x i <;> simp [sign, hi]
    simp [square]
  rw [if_neg h]
  let e : (I → Bool) ≃ (I → Bool) := ⟨flip i, flip i, twice i, twice i⟩
  have cancel := e.sum_comp (fun x => sign x i * sign x j)
  change ∑ x, sign (flip i x) i * sign (flip i x) j = ∑ x, sign x i * sign x j at cancel
  have neg (x : I → Bool) : sign (flip i x) i = -sign x i := by
    cases hi : x i <;> simp [sign, flip, hi]
  have same (x : I → Bool) : sign (flip i x) j = sign x j := by
    simp [sign, flip, Ne.symm h]
  simp_rw [neg, same, neg_mul, sum_neg_distrib] at cancel
  linarith

/-- Two receivers may list different whole-record candidates.
    The only surviving terms are common, with coefficient exactly one after averaging. -/
theorem lists (s t : Finset I) :
    ∑ x : I → Bool, (∑ i ∈ s, sign x i) * (∑ j ∈ t, sign x j) =
      (Fintype.card (I → Bool) : ℝ) * ((s ∩ t).card : ℝ) := by
  simp_rw [sum_mul, mul_sum]
  rw [sum_comm]
  have step (i : I) :
      ∑ x : I → Bool, ∑ j ∈ t, sign x i * sign x j =
        if i ∈ t then (Fintype.card (I → Bool) : ℝ) else 0 := by
    rw [sum_comm]
    simp_rw [matchSign]
    simp
  simp_rw [step]
  rw [← sum_filter]
  have eq : s.filter (· ∈ t) = s ∩ t := by ext i; simp
  rw [eq, sum_const, nsmul_eq_mul, mul_comm]

omit [Fintype I] [DecidableEq I] in
/-- Covering all positives by cheap accepted events needs corresponding leakage. -/
theorem unionCost (s : Finset I) (u v e : I → ℝ) (δ : ℝ)
    (bound : ∀ i ∈ s, u i ≤ v i + e i + δ) :
    ∑ i ∈ s, u i ≤ (∑ i ∈ s, v i) + (∑ i ∈ s, e i) + s.card * δ := by
  have H := sum_le_sum bound
  simpa [sum_add_distrib] using H

/-- A tail deduction for locally conditioned predictions. -/
theorem charge (u v e t cost err : ℝ) (ht : 0 ≤ t)
    (bad : u ≤ v + e + err) (pay : t * e ≤ cost) :
    t * (u - v - err) ≤ cost := by
  have h : u - v - err ≤ e := by linarith
  exact le_trans (mul_le_mul_of_nonneg_left h ht) pay

#print axioms twice
#print axioms matchSign
#print axioms lists
#print axioms unionCost
#print axioms charge

end HiddenGroups
