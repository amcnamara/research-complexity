import Mathlib.LinearAlgebra.Vandermonde
import Mathlib.Tactic.Ring

/-! The explicit inverse used to construct the circuit for any accepted tail. -/

namespace SweepInverse

open Finset

variable {K : Type*} [Field K]

def subspaceValue (r : ℕ) (d : ℕ → K) (x : K) :=
  ∑ i ∈ range (r + 1), d i * x ^ (2 ^ i)

def weight (r : ℕ) (d : ℕ → K) (x : K) (l : ℕ) :=
  (d 0)⁻¹ * ∑ i ∈ range (r + 1), if l < 2 ^ i then d i * x ^ (2 ^ i - 1 - l) else 0

private theorem expand (r : ℕ) (d : ℕ → K) (x z : K) :
    (∑ l ∈ range (2 ^ r), weight r d x l * z ^ l) =
    (d 0)⁻¹ * ∑ i ∈ range (r + 1), d i *
      ∑ l ∈ range (2 ^ i), z ^ l * x ^ (2 ^ i - 1 - l) := by
  simp only [weight, mul_assoc, ← mul_sum]
  congr 1
  simp only [sum_mul]
  rw [sum_comm]
  apply sum_congr rfl
  intro i hi
  have hm : 2 ^ i ≤ 2 ^ r := Nat.pow_le_pow_right (by decide) (Nat.le_of_lt_succ (mem_range.mp hi))
  have hfilter : (range (2 ^ r)).filter (fun l => l < 2 ^ i) = range (2 ^ i) := by
    ext l
    simp only [mem_filter, mem_range, and_iff_right_iff_imp]
    exact fun h => lt_of_lt_of_le h hm
  simp only [ite_mul, zero_mul, ← sum_filter, hfilter, mul_sum]
  exact sum_congr rfl fun _ _ => by ring

theorem other_node (r : ℕ) (d : ℕ → K) {x z : K} (hz : z ≠ x)
    (he : subspaceValue r d z = subspaceValue r d x) :
    (∑ l ∈ range (2 ^ r), weight r d x l * z ^ l) = 0 := by
  rw [expand]
  simp_rw [geom₂_sum hz, ← mul_div_assoc, mul_sub]
  simp only [div_eq_mul_inv, ← sum_mul, sum_sub_distrib]
  unfold subspaceValue at he
  rw [he, sub_self, zero_mul, mul_zero]

private theorem at_self (n : ℕ) (x : K) :
    (∑ l ∈ range n, x ^ l * x ^ (n - 1 - l)) = (n : K) * x ^ (n - 1) := by
  calc
    _ = ∑ _l ∈ range n, x ^ (n - 1) := by
      refine sum_congr rfl ?_
      intro l hl
      rw [← pow_add, add_tsub_cancel_of_le (Nat.le_sub_one_of_lt (mem_range.mp hl))]
    _ = _ := by simp [nsmul_eq_mul]

theorem same_node [CharP K 2] (r : ℕ) (d : ℕ → K) (x : K) (hd : d 0 ≠ 0) :
    (∑ l ∈ range (2 ^ r), weight r d x l * x ^ l) = 1 := by
  rw [expand, sum_range_succ']
  have ht : (2 : K) = 0 := by simpa using CharP.cast_eq_zero K 2
  simp_rw [at_self, Nat.cast_pow]
  simp [ht, pow_succ, hd]

/-- The exponent l indexes the physical sweeps. The inner sum is the column
value for one group, with no promise on the received row values y. -/
theorem recover [CharP K 2] {I : Type*} [Fintype I]
    (r : ℕ) (d : ℕ → K) (hd : d 0 ≠ 0) (x y : I → K) (hx : Function.Injective x)
    (h : ∀ i j, subspaceValue r d (x i) = subspaceValue r d (x j)) (a : I) :
    (∑ l ∈ range (2 ^ r), weight r d (x a) l * ∑ i, y i * x i ^ l) = y a := by
  classical
  simp only [mul_sum]
  rw [sum_comm]
  have hswap (i : I) :
      (∑ l ∈ range (2 ^ r), weight r d (x a) l * (y i * x i ^ l)) =
      y i * ∑ l ∈ range (2 ^ r), weight r d (x a) l * x i ^ l := by
    rw [mul_sum]
    exact sum_congr rfl fun _ _ => by ring
  simp_rw [hswap]
  rw [sum_eq_single_of_mem a (mem_univ a), same_node r d (x a) hd, mul_one]
  intro i _ hi
  rw [other_node r d (hx.ne hi) (h i a), mul_zero]

#print axioms other_node
#print axioms same_node
#print axioms recover

end SweepInverse
