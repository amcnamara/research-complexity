import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace WallDirections
open Finset

/-- The leading union can only come from the leading term of
    every factor. Products are taken as functions on the cube. -/
theorem leading {I : Type*} (s : Finset I) (top chosen : I → ℕ)
    (bound : ∀ i ∈ s, chosen i ≤ top i)
    (weight : ℕ) (sub : weight ≤ ∑ i ∈ s, chosen i)
    (eq : weight = ∑ i ∈ s, top i) :
    ∀ i ∈ s, chosen i = top i := by
  intro i hi
  by_contra h
  have lt := Finset.sum_lt_sum bound
    ⟨i,hi,lt_of_le_of_ne (bound i hi) h⟩
  omega

/-- A vanishing linear combination of different leading unions
    cannot have a nonzero term of largest weight. -/
theorem eliminate {I : Type*} [DecidableEq I] (s : Finset I) (a col : I → ℝ)
    (i : I) (hi : i ∈ s) (pivot : col i ≠ 0)
    (upper : ∀ j ∈ s, j ≠ i → a j = 0 ∨ col j = 0)
    (relation : ∑ j ∈ s, a j * col j = 0) : a i = 0 := by
  rw [sum_eq_single_of_mem i hi (fun j hj hji =>
    mul_eq_zero.mpr (upper j hj hji))] at relation
  exact (mul_eq_zero.mp relation).resolve_right pivot

/-- Matching and incidence inequalities imply the dimension bound. -/
theorem count (u m b L : ℕ) (matching : m ≤ 2*L) (degree : b ≤ 2*L+1)
    (cover : u ≤ 1 + 2*m*b) : u ≤ 1 + 4*L*(2*L+1) := by
  have h := Nat.mul_le_mul (show 2*m ≤ 4*L by omega) degree
  omega

/-- Pairing restriction. The three eigenspaces all receive a
    fixed fraction of the original mass. -/
theorem trace (one star cycle sum bound : ℝ) (h₁ : 0 ≤ one)
    (h₂ : 0 ≤ star) (h₃ : 0 ≤ cycle)
    (e f g : ℝ) (a : 1/8 ≤ e) (b : 1/8 ≤ f) (c : 1/8 ≤ g)
    (value : sum = e*one + f*star + g*cycle)
    (upper : sum ≤ bound) : one+star+cycle ≤ 8*bound := by
  linarith [mul_le_mul_of_nonneg_right a h₁, mul_le_mul_of_nonneg_right b h₂,
    mul_le_mul_of_nonneg_right c h₃]

/-- Two wall normals aligned with one restricted slot cannot span a plane. -/
theorem proportional {x y z w a b : ℝ}
    (first : a*x = b*z) (second : a*y = b*w) (nz : a ≠ 0) :
    x*w - y*z = 0 := by
  apply (mul_eq_zero.mp (show a*(x*w-y*z) = 0 by
    rw [mul_sub, ← mul_assoc, ← mul_assoc, first, second]
    ring)).resolve_left nz

/-- A matching of size at least twice the logarithmic parameter
    already contradicts the homogeneous product count. -/
theorem matching (m L t : ℕ) (hl : 0 < L)
    (ht : t + 1 ≤ 2^L) (h : 2^m ≤ 1 + m*t) : m ≤ 2*L := by
  have grow : ∀ n : ℕ, n+1 ≤ 2^n := by
    intro n
    induction n with
    | zero => simp
    | succ n ih => rw [pow_succ]; omega
  by_contra! large
  let r := m - L
  have le : m ≤ 2*r := by unfold r; omega
  have inc : 2*r ≤ 2^r := by
    have hr : 1 ≤ r := by omega
    have h' := grow (r-1)
    have eq : 2^r = 2^(r-1)*2 := by
      rw [← pow_succ, Nat.sub_add_cancel hr]
    omega
  have u := Nat.mul_le_mul (le.trans inc) ht
  rw [← pow_add, show r+L=m by unfold r; omega, Nat.mul_add, Nat.mul_one] at u
  omega

#print axioms matching

#print axioms leading
#print axioms eliminate
#print axioms count
#print axioms trace
#print axioms proportional
end WallDirections
