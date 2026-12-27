import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Nat.Basic

/-!
For the total deletion bound. Count all live histories, even dead ends.
Use the integer capacity 2^(remaining penalty) in place of prefix mass.
-/

namespace TotalDeletions
open Finset

def penalty (d : ℕ) := 3 - d

/-- A nonempty raw row has at least eight tuples. An affine space of dimension
d contains at most 2^d tuples. These two numerical facts are hypotheses. -/
theorem price_one (d raw left : ℕ) (hr : 8 ≤ raw) (hl : left ≤ 2 ^ d) :
    7 * penalty d ≤ 3 * (raw - left) := by
  unfold penalty
  by_cases h : 3 ≤ d
  · omega
  have cases : d = 0 ∨ d = 1 ∨ d = 2 := by omega
  rcases cases with rfl | rfl | rfl <;> simp only [pow_zero, pow_one, pow_two, Nat.reduceMul] at hl <;> omega

variable {V H : Type}

theorem total_price (U : Finset V) (d raw left : V → ℕ) (b : ℕ)
    (hr : ∀ w ∈ U, 8 ≤ raw w) (hl : ∀ w ∈ U, left w ≤ 2 ^ d w)
    (budget : ∑ w ∈ U, (raw w - left w) ≤ b) :
    ∑ w ∈ U, penalty (d w) ≤ min (3 * U.card) (3 * b / 7) := by
  have h₁ := sum_le_sum (s := U) fun w hw => price_one _ _ _ (hr w hw) (hl w hw)
  rw [← mul_sum, ← mul_sum] at h₁
  have h₂ : ∑ w ∈ U, penalty (d w) ≤ ∑ _w ∈ U, 3 :=
    sum_le_sum fun _ _ => Nat.sub_le _ _
  rw [sum_const, nsmul_eq_mul, Nat.cast_id, Nat.mul_comm] at h₂
  omega

variable [DecidableEq V] [DecidableEq H]

def capacity (k : V → ℕ) (rest : H → Finset V) (p : H) : ℕ :=
  2 ^ (∑ w ∈ rest p, k w)

def Branch (k : V → ℕ) (rest : H → Finset V) (p : H) (kids : Finset H) : Prop :=
  (kids.card ≤ 1 ∧ ∀ q ∈ kids, rest q = rest p) ∨
  ∃ w ∈ rest p, kids.card ≤ 2 ^ k w ∧ ∀ q ∈ kids, rest q = (rest p).erase w

omit [DecidableEq H] in
theorem children (k : V → ℕ) (rest : H → Finset V) (p : H) (kids : Finset H)
    (step : Branch k rest p kids) :
    ∑ q ∈ kids, capacity k rest q ≤ capacity k rest p := by
  rcases step with ⟨size, same⟩ | ⟨w, fresh, size, smaller⟩
  · calc
      _ = ∑ _q ∈ kids, capacity k rest p := sum_congr rfl fun q hq => by
        simp only [capacity, same q hq]
      _ = kids.card * capacity k rest p := by simp
      _ ≤ 1 * capacity k rest p := Nat.mul_le_mul_right _ size
      _ = _ := one_mul _
  · let c := 2 ^ (∑ z ∈ (rest p).erase w, k z)
    calc
      _ = ∑ _q ∈ kids, c := sum_congr rfl fun q hq => by
        simp only [capacity, smaller q hq, c]
      _ = kids.card * c := by simp
      _ ≤ 2 ^ k w * c := Nat.mul_le_mul_right _ size
      _ = _ := by
        unfold capacity c
        rw [← pow_add, add_sum_erase _ _ fresh]

/-- A new row can be chosen as a function of the whole history. -/
theorem width (k : V → ℕ) (rest : H → Finset V) (L : ℕ → Finset H)
    (root : H) (parent : H → H) (K : ℕ)
    (start : L 0 = {root})
    (cap : ∑ w ∈ rest root, k w ≤ K)
    (prev : ∀ i, ∀ q ∈ L (i+1), parent q ∈ L i)
    (step : ∀ i, ∀ p ∈ L i,
      Branch k rest p ((L (i+1)).filter fun q => parent q = p)) (n : ℕ) :
    (L n).card ≤ 2 ^ K := by
  have total (i : ℕ) : ∑ p ∈ L i, capacity k rest p ≤ 2 ^ K := by
    induction i with
    | zero =>
      rw [start, sum_singleton, capacity]
      exact Nat.pow_le_pow_right (by decide) cap
    | succ i ih =>
      rw [← sum_fiberwise_of_maps_to (prev i) (capacity k rest)]
      exact (sum_le_sum fun p hp => children k rest p _ (step i p hp)).trans ih
  calc
    _ = ∑ _p ∈ L n, 1 := by simp
    _ ≤ ∑ p ∈ L n, capacity k rest p := sum_le_sum fun _ _ => Nat.one_le_two_pow
    _ ≤ _ := total n

#print axioms TotalDeletions.price_one
#print axioms TotalDeletions.total_price
#print axioms TotalDeletions.children
#print axioms TotalDeletions.width

end TotalDeletions
