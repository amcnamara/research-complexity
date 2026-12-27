import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

namespace Gate.Pair
open Finset

theorem alternative (g h lo hi a b : Bool) (rise : g = true → h = true)
    (bad : (if g then lo else hi) = false)
    (good : (if h then a else b) = true) :
    a = true ∨ hi = false := by
  cases g <;> cases h <;> simp_all

/-- A and B indicate the two kinds of useful tests for a pair. -/
theorem step {X Y : Type} (U : Finset X) (V : Finset Y)
    (u : U.Nonempty) (v : V.Nonempty)
    (A B : X → Y → ℕ)
    (covers : ∀ x ∈ U, ∀ y ∈ V, 1 ≤ A x y + B x y) :
    (∃ y ∈ V, U.card ≤ 2 * ∑ x ∈ U, A x y) ∨
    (∃ x ∈ U, V.card ≤ 2 * ∑ y ∈ V, B x y) := by
  by_contra q
  have ha : ∀ y ∈ V, 2 * ∑ x ∈ U, A x y < U.card :=
    fun y yv => lt_of_not_ge fun h => q (.inl ⟨y, yv, h⟩)
  have hb : ∀ x ∈ U, 2 * ∑ y ∈ V, B x y < V.card :=
    fun x xu => lt_of_not_ge fun h => q (.inr ⟨x, xu, h⟩)
  have ha' := sum_lt_sum_of_nonempty v ha
  have hb' := sum_lt_sum_of_nonempty u hb
  have hc : (∑ _x ∈ U, ∑ _y ∈ V, (1:ℕ)) ≤
      ∑ x ∈ U, ∑ y ∈ V, (A x y + B x y) :=
    sum_le_sum fun x xu => sum_le_sum fun y yv => covers x xu y yv
  simp only [sum_const, nsmul_eq_mul, Nat.cast_id, ← mul_sum] at ha' hb'
  simp only [sum_const, nsmul_eq_mul, Nat.cast_id, mul_one, sum_add_distrib] at hc
  rw [sum_comm, Nat.mul_comm V.card] at ha'
  omega

theorem halving (m : ℕ) (sizes : ℕ → ℕ)
    (start : sizes 0 < 2^m)
    (shrink : ∀ j < m, 2 * sizes (j+1) ≤ sizes j) : sizes m = 0 := by
  have h : ∀ j ≤ m, 2^j * sizes j ≤ sizes 0 := by
    intro j
    induction j with
    | zero => simp
    | succ j ih =>
      intro hj
      rw [pow_succ, mul_assoc]
      exact (Nat.mul_le_mul_left _ (shrink j hj)).trans (ih (by omega))
  exact Nat.eq_zero_of_le_zero (by
    by_contra q
    have z : 2^m * 1 ≤ sizes 0 :=
      (Nat.mul_le_mul_left _ (show 1 ≤ sizes m by omega)).trans (h m le_rfl)
    omega)

theorem costs (n M b : ℕ) (nonzero : 1 ≤ M) (copies : M ≤ n) :
    M*b + (M-1) + 1 ≤ n*(b+1) := by
  have h := Nat.mul_le_mul_right b copies
  rw [Nat.mul_add, Nat.mul_one]
  omega

#print axioms alternative
#print axioms step
#print axioms halving
#print axioms costs
end Gate.Pair
