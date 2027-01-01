import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-! Local steps for one-or-two hit masks on binary words. -/
namespace MixtureBlocks

open Finset

/-- With full cross constraints one side has a constant count at most one. -/
theorem oneSide {I J : Type*} [Nonempty I] [Nonempty J]
    (a : I → ℕ) (b : J → ℕ) (c : ℕ)
    (tight : ∀ i j, 1 ≤ a i + b j + c ∧ a i + b j + c ≤ 2) :
    (∀ i, a i = 0) ∨ (∀ i, a i = 1) ∨ (∀ j, b j = 0) ∨ (∀ j, b j = 1) := by
  by_contra! bad
  obtain ⟨⟨i, hi⟩, ⟨k, hk⟩, ⟨j, hj⟩, ⟨l, hl⟩⟩ := bad
  have h := tight i j
  have h' := tight k j
  have h'' := tight i l
  have h''' := tight k l
  omega

/-- Integral form of the per-block entropy estimate. -/
theorem ternary (j : ℕ) : j^3 ≤ 3^j := by
  induction j with
  | zero => decide
  | succ j ih =>
    rw [pow_succ 3 j]
    by_cases small : j < 3
    · have : j = 0 ∨ j = 1 ∨ j = 2 := by omega
      rcases this with rfl | rfl | rfl <;> decide
    · have h : 3 ≤ j := by omega
      have p : j ≤ j^2 := by nlinarith
      have q : 3 * j^2 ≤ j^3 := by
        rw [show j^3 = j*j^2 by ring]
        exact Nat.mul_le_mul_right (j^2) h
      nlinarith

/-- The block choices multiply, including different sizes of blocks. -/
theorem blockCounts {I : Type*} (s : Finset I) (d : I → ℕ) :
    (∏ i ∈ s, d i)^3 ≤ 3^(∑ i ∈ s, d i) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | @insert i s hi ih =>
    rw [prod_insert hi, sum_insert hi, pow_add, mul_pow]
    exact Nat.mul_le_mul (ternary (d i)) ih

/-- Even paying a factor four, 90 coordinates suffice for the 5/9 charge. -/
theorem discount {I : Type*} (s : Finset I) (d : I → ℕ) (hz : 90 ≤ ∑ i ∈ s, d i) :
    (4 * ∏ i ∈ s, d i)^9 ≤ 2^(5 * ∑ i ∈ s, d i) := by
  let z := ∑ i ∈ s, d i
  let f := ∏ i ∈ s, d i
  have ht : f^3 ≤ 3^z := blockCounts s d
  have h15 : f^15 ≤ 2^(8*z) := by
    calc
      f^15 = (f^3)^5 := pow_mul f 3 5
      _ ≤ (3^z)^5 := Nat.pow_le_pow_left ht 5
      _ = (3^5)^z := by rw [← pow_mul, ← pow_mul, Nat.mul_comm z]
      _ ≤ (2^8)^z := Nat.pow_le_pow_left (by decide) z
      _ = 2^(8*z) := (pow_mul 2 8 z).symm
  change (4*f)^9 ≤ 2^(5*z)
  suffices h : ((4*f)^9)^5 ≤ (2^(5*z))^5 by
    by_contra! hn
    exact (not_le_of_gt (Nat.pow_lt_pow_left hn (by decide : 5 ≠ 0))) h
  calc
    ((4*f)^9)^5 = 2^90 * (f^15)^3 := by
      rw [← pow_mul, mul_pow, ← pow_mul]
      norm_num
    _ ≤ 2^90 * (2^(8*z))^3 := Nat.mul_le_mul_left _ (Nat.pow_le_pow_left h15 _)
    _ = 2^(90+8*z*3) := by rw [← pow_mul, pow_add]
    _ ≤ 2^(5*z*5) := Nat.pow_le_pow_right (by decide) (by change 90 ≤ z at hz; omega)
    _ = (2^(5*z))^5 := pow_mul 2 (5*z) 5

/-- Degree deviations suffice uniformly for every subsequent deletion. -/
theorem remaining (mass edges err deleted : ℝ) (hm : 0 ≤ mass)
    (he : 2*mass ≤ 2*edges+err) (herr : err ≤ mass/16)
    (hd : deleted ≤ mass/4 + err) : mass/2 ≤ edges-deleted := by
  linarith

/-- Accounting for successive choices without assuming independence. -/
theorem accounting (v h fixed ordinary paid : ℝ)
    (hdrop : paid ≤ ordinary + 5*fixed/9)
    (hsize : h-paid ≤ v-ordinary-fixed) :
    fixed ≤ 9*(v-h)/4 := by
  linarith

#print axioms oneSide
#print axioms ternary
#print axioms blockCounts
#print axioms discount
#print axioms remaining
#print axioms accounting
end MixtureBlocks
