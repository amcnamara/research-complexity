import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Nat.Basic

namespace Adaptive

/-- A high-end change can survive a flat positive segment only
when the bottom positive exceeds even the top deletion. -/
theorem topChange {b t z : ℕ} (change : z < t) : z < b ∨ b < t := by omega

theorem persistent {b t p z : ℕ} (gap : t < b)
    (positive : b ≤ p) (deleted : z ≤ t) : z < p := by omega

def rises (f : ℕ → ℕ) (i : ℕ) : ℕ :=
  if f i < f (i+1) then 1 else 0

def hits (f : ℕ → ℕ) (r d : ℕ) : ℕ :=
  if f r < f (r+d) then 1 else 0

/-- One union bound over successive shifts of a window. -/
theorem split (f : ℕ → ℕ) (r d : ℕ) :
    hits f r (d+1) ≤ hits f r d + rises f (r+d) := by
  unfold hits rises
  simp only [← Nat.add_assoc]
  split_ifs <;> omega

open Finset
theorem count (f : ℕ → ℕ) (n d : ℕ) :
    ∑ r ∈ range n, hits f r d ≤ d * ∑ i ∈ range (n+d), rises f i := by
  induction d with
  | zero => simp [hits]
  | succ d ih =>
    have sub : ∑ i ∈ range (n+d), rises f i ≤
        ∑ i ∈ range (n+(d+1)), rises f i :=
      sum_le_sum_of_subset (range_mono (by omega))
    have slice : ∑ r ∈ range n, rises f (r+d) ≤
        ∑ i ∈ range (n+(d+1)), rises f i := by
      have h := sum_range_add (rises f) d n
      simp_rw [Nat.add_comm d] at h
      omega
    calc
      _ ≤ ∑ r ∈ range n, (hits f r d + rises f (r+d)) :=
        sum_le_sum (fun r _ => split f r d)
      _ ≤ _ := by
        rw [sum_add_distrib, Nat.succ_mul]
        exact Nat.add_le_add (ih.trans (Nat.mul_le_mul_left _ sub)) slice

#print axioms topChange
#print axioms persistent
#print axioms count
end Adaptive
