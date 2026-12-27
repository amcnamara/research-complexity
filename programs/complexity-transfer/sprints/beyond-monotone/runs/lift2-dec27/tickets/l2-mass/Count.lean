import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Tactic.Linarith

/-! A Walsh-matrix proof of the local counting and equality step. -/
namespace MassCount
open Finset

variable {X I : Type} [Fintype X] [DecidableEq X] [Fintype I]

theorem energy (W : X → X → ℤ) (A : Finset X)
    (orth : ∀ x y, ∑ d, W x d * W y d =
      if x = y then (Fintype.card X : ℤ) else 0) :
    ∑ d, (∑ x ∈ A, W x d)^2 = (A.card : ℤ) * Fintype.card X := by
  calc
    _ = ∑ x ∈ A, ∑ y ∈ A, ∑ d, W x d * W y d := by
      simp_rw [pow_two, sum_mul, mul_sum]
      rw [sum_comm]
      exact sum_congr rfl fun x _ => sum_comm
    _ = _ := by
      simp_rw [orth]
      simp

/-- Z is the zero normal, C covers nonzero normals only.
    On each of these normal columns the sign is constant over A. -/
theorem flatBound (W : X → X → ℤ) (Z : X) (A C : Finset X)
    (orth : ∀ x y, ∑ d, W x d * W y d =
      if x = y then (Fintype.card X : ℤ) else 0)
    (nz : Z ∉ C)
    (flat : ∀ d ∈ insert Z C, ∃ b : ℤ, b^2 = 1 ∧ ∀ x ∈ A, W x d = b) :
    A.card * (C.card + 1) ≤ Fintype.card X := by
  have h : ∑ d ∈ insert Z C, (∑ x ∈ A, W x d)^2 ≤
      ∑ d, (∑ x ∈ A, W x d)^2 :=
    sum_le_sum_of_subset_of_nonneg (subset_univ _) fun _ _ _ => sq_nonneg _
  have term : ∀ d ∈ insert Z C, (∑ x ∈ A, W x d)^2 = (A.card : ℤ)^2 := by
    intro d hd
    obtain ⟨b, hb, hw⟩ := flat d hd
    rw [sum_congr rfl hw, sum_const, nsmul_eq_mul, mul_pow, hb, mul_one]
  rw [energy W A orth, sum_congr rfl term, sum_const, nsmul_eq_mul,
      card_insert_of_not_mem nz] at h
  by_cases ha : A.card = 0
  · simp [ha]
  have pos : 0 < (A.card : ℤ) := Int.ofNat_pos.mpr (Nat.pos_of_ne_zero ha)
  have bound : (A.card : ℤ) * (↑(C.card+1 : ℕ)) ≤ (Fintype.card X : ℤ) := by
    apply le_of_mul_le_mul_left _ pos
    nlinarith
  exact_mod_cast bound

theorem sharp (a c : I → ℕ) (n : ℕ) (hn : 2 ≤ n)
    (flat : ∀ i, a i * (c i + 1) ≤ n)
    (cover : n * (n-1) ≤ ∑ i, a i * c i) :
    n ≤ Fintype.card I ∧
    (Fintype.card I = n → ∀ i, a i = 1) := by
  have per : ∀ i, a i * c i ≤ n-1 := by
    intro i
    have h := flat i
    rw [Nat.mul_add, Nat.mul_one] at h
    by_cases hz : a i = 0
    · simp [hz]
    omega
  have total : (∑ i, a i * c i) ≤ Fintype.card I * (n-1) := by
    simpa using sum_le_sum (s := univ) (fun i _ => per i)
  constructor
  · exact le_of_mul_le_mul_right (cover.trans total) (show 0 < n-1 by omega)
  intro eq i
  have h := flat i
  rw [Nat.mul_add, Nat.mul_one] at h
  have lower : n-1 ≤ a i * c i := by
    by_contra! bad
    have strict : (∑ j, a j * c j) < ∑ _j : I, (n-1) :=
      sum_lt_sum (fun j _ => per j) ⟨i, mem_univ i, bad⟩
    simp only [sum_const, card_univ, nsmul_eq_mul, Nat.cast_id, eq] at strict
    omega
  by_cases hz : a i = 0
  · rw [hz, zero_mul] at lower
    omega
  omega

#print axioms energy
#print axioms flatBound
#print axioms sharp
end MassCount
