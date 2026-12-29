import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Nat.Log
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace DependentSwitches
open Finset

variable {α ι : Type*}

-- One address position. Count ordered pairs, allowing any multiplicities.
theorem one_column (S : Finset α) (f : α → Fin 16) :
    16 * (∑ x ∈ S, ∑ y ∈ S, if f x = f y then 0 else 1 : ℕ) ≤ 15 * S.card ^ 2 := by
  let n (c : Fin 16) : ℕ := ∑ x ∈ S, if f x = c then 1 else 0
  have total : ∑ c, n c = S.card := by
    unfold n
    rw [sum_comm]
    simp
  have same : ∑ c, n c ^ 2 =
      ∑ x ∈ S, ∑ y ∈ S, if f x = f y then 1 else 0 := by
    simp only [n, sq, sum_mul, mul_sum]
    rw [sum_comm]
    refine sum_congr rfl fun x _ => ?_
    rw [sum_comm]
    refine sum_congr rfl fun y _ => ?_
    simp [ite_mul, eq_comm]
  have all : (∑ x ∈ S, ∑ y ∈ S, if f x = f y then 0 else 1 : ℕ) +
      (∑ x ∈ S, ∑ y ∈ S, if f x = f y then 1 else 0 : ℕ) = S.card ^ 2 := by
    have fact (x y : α) : (if f x = f y then 0 else 1 : ℕ) +
        (if f x = f y then 1 else 0 : ℕ) = 1 := by split <;> rfl
    simp only [← sum_add_distrib, fact]
    simp [sq, nsmul_eq_mul]
  have cs := sum_mul_sq_le_sq_mul_sq univ (fun _ : Fin 16 => (1 : ℕ)) n
  simp only [one_mul, total, same, one_pow, sum_const, card_univ,
    Fintype.card_fin, nsmul_eq_mul, Nat.cast_id, mul_one] at cs
  omega

def distance (U : Finset ι) (f : α → ι → Fin 16) (x y : α) : ℕ :=
  ∑ j ∈ U, if f x j = f y j then 0 else 1

-- The exceptional count K includes the point itself. This form counts
-- all rows directly, without first extracting a separated sublist.
theorem list_bound (S : Finset α) (U : Finset ι) (f : α → ι → Fin 16)
    (r K : ℕ) (pos : 0 < r) (small : 32 * U.card ≤ 33 * r)
    (few : ∀ x ∈ S, (S.filter fun y => distance U f x y ≤ r).card ≤ K) :
    17 * S.card ≤ 512 * K := by
  let D := ∑ x ∈ S, ∑ y ∈ S, distance U f x y
  have upper : 16 * D ≤ U.card * (15 * S.card ^ 2) := by
    have eq : D = ∑ j ∈ U, ∑ x ∈ S, ∑ y ∈ S, if f x j = f y j then 0 else 1 := by
      unfold D distance
      rw [sum_comm (s := U)]
      exact sum_congr rfl fun _ _ => sum_comm
    rw [eq, mul_sum]
    have each : (∑ j ∈ U, 16 * (∑ x ∈ S, ∑ y ∈ S, if f x j = f y j then 0 else 1 : ℕ)) ≤
        ∑ _j ∈ U, 15 * S.card ^ 2 := sum_le_sum fun j _ => one_column S (fun x => f x j)
    simpa only [sum_const, nsmul_eq_mul, Nat.cast_id] using each
  have lower : S.card * (S.card * r) ≤ D + S.card * (K * r) := by
    have row (x : α) (hx : x ∈ S) :
        S.card * r ≤ (∑ y ∈ S, distance U f x y) + K * r := by
      have a : (∑ _y ∈ S, r) ≤
          ∑ y ∈ S, (distance U f x y + if distance U f x y ≤ r then r else 0) := by
        apply sum_le_sum
        intro y _
        split <;> omega
      rw [sum_add_distrib, ← sum_filter, sum_const, sum_const, nsmul_eq_mul, nsmul_eq_mul] at a
      exact a.trans (Nat.add_le_add_left (Nat.mul_le_mul_right r (few x hx)) _)
    have a : (∑ _x ∈ S, S.card * r) ≤
        ∑ x ∈ S, ((∑ y ∈ S, distance U f x y) + K * r) :=
      sum_le_sum row
    rw [sum_add_distrib, sum_const, sum_const, nsmul_eq_mul, nsmul_eq_mul] at a
    exact a
  by_cases z : S.card = 0
  · simp [z]
  apply Nat.le_of_mul_le_mul_left _ (Nat.mul_pos (Nat.pos_of_ne_zero z) pos)
  have c := Nat.mul_le_mul_right (15 * S.card ^ 2) small
  linarith only [c, upper, lower]

-- Cost of the coarse and fine searches with the width-seven fallback.
theorem search_budget (j M N v : ℕ) (base : 8400 * N ≤ v + 8400)
    (slack : 8192 * 8400 * (2^j * (M+1) + 1) ≤ 208 * v) :
    Nat.clog 2 (M + (N + (2^j-1)) / 2^j) + j + 17 ≤ Nat.clog 2 (16*v) := by
  let H := Nat.clog 2 (16*v)
  have cap : 16*v ≤ 2^H := Nat.le_pow_clog (by decide) _
  have pos : 0 < (2:ℕ)^j := Nat.pow_pos (by decide)
  have ceil := Nat.div_mul_le_self (N + (2^j-1)) (2^j)
  have room : (M + (N + (2^j-1)) / 2^j) * 2^j * 2^17 ≤ 2^H := by
    rw [Nat.mul_add (2^j) M 1, Nat.mul_one, Nat.mul_comm _ M] at slack
    rw [Nat.add_mul]
    omega
  have jbound : j + 17 ≤ H := by
    apply (Nat.pow_le_pow_iff_right (by decide : 1 < (2:ℕ))).mp
    rw [Nat.pow_add]
    rw [Nat.mul_add (2^j) M 1, Nat.mul_one] at slack
    omega
  have key : 2^H = 2^(H-(j+17)) * 2^j * 2^17 := by
    rw [← Nat.pow_add, ← Nat.pow_add, Nat.add_assoc, Nat.sub_add_cancel jbound]
  rw [key] at room
  have aux := Nat.le_of_mul_le_mul_right
    (Nat.le_of_mul_le_mul_right room (Nat.pow_pos (by decide))) pos
  have le := Nat.clog_mono_right 2 aux
  rw [Nat.clog_pow 2 _ (by decide)] at le
  change _ ≤ H
  omega

#print axioms one_column
#print axioms list_bound
#print axioms search_budget
end DependentSwitches
