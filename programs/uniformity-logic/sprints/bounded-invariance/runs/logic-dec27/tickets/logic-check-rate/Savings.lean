import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Data.Fintype.Pi
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/-! Counting the records in the review of logic-syntax-rate.
An entry is just a binary string of length j ≤ k, so there are 2^j
possibilities. Give each string integer weight 2^j * 3^(k-j).
Only the list of lengths is needed to sum these multiplicities. -/

namespace RateSavings
open Finset

abbrev Lengths (k L : ℕ) := Fin L → Fin (k+1)
variable {k L : ℕ}

def total (v : Lengths k L) : ℕ := ∑ i, (v i).val
def deficit (v : Lengths k L) : ℕ := ∑ i, (k - (v i).val)
def count (v : Lengths k L) : ℕ := 2 ^ total v
def charge (v : Lengths k L) : ℕ := 2 ^ total v * 3 ^ deficit v

theorem account (v : Lengths k L) : total v + deficit v = k*L := by
  unfold total deficit
  rw [← sum_add_distrib]
  have eq (i : Fin L) : (v i).val + (k - (v i).val) = k :=
    Nat.add_sub_of_le (Nat.lt_succ_iff.mp (v i).isLt)
  simp [eq, Nat.mul_comm]

theorem one (k : ℕ) :
    (∑ j : Fin (k+1), 4 ^ j.val * 3 ^ (k - j.val)) + 3^(k+1) = (4:ℕ)^(k+1) := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [Fin.sum_univ_succ]
    simp only [Fin.val_zero, Fin.val_succ, Nat.sub_zero, Nat.succ_sub_succ_eq_sub,
      pow_zero, one_mul]
    have step : ∀ j : Fin (k+1), 4^(j.val+1) * 3^(k-j.val) =
        (4:ℕ) * (4^j.val * 3^(k-j.val)) := by
      intro j
      rw [pow_succ']
      ring
    simp_rw [step]
    rw [← Finset.mul_sum, pow_succ 3 (k+1), pow_succ 4 (k+1)]
    linarith only [ih]

theorem mass (k L : ℕ) :
    ∑ v : Lengths k L, count v * charge v ≤ (2:ℕ) ^ (2*(k+1)*L) := by
  let m (j : Fin (k+1)) : ℕ := 4 ^ j.val * 3 ^ (k - j.val)
  have eq (v : Lengths k L) : count v * charge v = ∏ i, m (v i) := by
    unfold count charge total deficit m
    rw [prod_mul_distrib, prod_pow_eq_pow_sum, prod_pow_eq_pow_sum, ← mul_assoc,
        ← mul_pow]
    rfl
  have bound : ∑ j, m j ≤ 4^(k+1) := Nat.le.intro (one k)
  simp_rw [eq]
  rw [← Fintype.prod_sum (κ := fun _ : Fin L => Fin (k+1)) (fun _ j => m j)]
  rw [prod_const, card_univ, Fintype.card_fin, pow_mul 2 _ L, pow_mul 2 2 (k+1)]
  exact Nat.pow_le_pow_left bound L

private theorem large (v : Lengths k L) (t : ℕ) (h : 2*t ≤ deficit v) :
    2^(k*L+t) ≤ charge v := by
  have aux : 2^(deficit v + t) ≤ 3^deficit v := by
    calc
      2^(deficit v + t) = 2^(deficit v - 2*t) * (2^3)^t := by
        rw [← pow_mul, ← pow_add]
        congr 1
        omega
      _ ≤ 3^(deficit v - 2*t) * (3^2)^t := Nat.mul_le_mul
        (Nat.pow_le_pow_left (by decide) _) (Nat.pow_le_pow_left (by decide) _)
      _ = 3^deficit v := by rw [← pow_mul, ← pow_add, Nat.sub_add_cancel h]
  rw [← account v, Nat.add_assoc, pow_add]
  exact Nat.mul_le_mul_left _ aux

/-- At most 2^(k*L) possibilities even after including a bits of boundary
information per block and a further L bits, if the total shortening is
at least 2*(a+3)*L. There is no factor for choosing the lengths. -/
theorem saving (a k L : ℕ) :
    (∑ v ∈ univ.filter (fun v : Lengths k L => 2*(a+3)*L ≤ deficit v), count v) *
      2^((a+1)*L) ≤ 2^(k*L) := by
  let good := univ.filter (fun v : Lengths k L => 2*(a+3)*L ≤ deficit v)
  have h : (∑ v ∈ good, count v) * 2^(k*L+(a+3)*L) ≤ 2^(2*(k+1)*L) := by
    rw [Finset.sum_mul]
    refine le_trans ?_ (mass k L)
    refine le_trans ?_ (sum_le_sum_of_subset (s := good) (subset_univ _))
    apply sum_le_sum
    intro v hv
    apply Nat.mul_le_mul_left
    apply large
    rw [← Nat.mul_assoc]
    exact (mem_filter.mp hv).2
  apply Nat.le_of_mul_le_mul_right (c := 2^((k+2)*L)) _ (by exact Nat.pow_pos (by decide))
  rw [Nat.mul_assoc, ← pow_add, ← pow_add,
    show (a+1)*L + (k+2)*L = k*L + (a+3)*L by ring,
    show k*L + (k+2)*L = 2*(k+1)*L by ring]
  exact h

#print axioms account
#print axioms one
#print axioms mass
#print axioms saving

end RateSavings
