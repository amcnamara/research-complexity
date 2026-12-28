import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination

namespace Place
open Finset

/-- Average over the stabilizer fixing the specified names pointwise.
    ok is the fraction of matching placements for a decorated child. -/
theorem sumChildren {ι : Type*} [Fintype ι] (w ok den : ι → ℚ) (base : ℚ)
    (hd : ∀ i, den i ≠ 0) (hm : ∀ i, ok i = den i / base) :
    (∑ i, w i * ok i / den i) = (∑ i, w i) / base := by
  rw [div_eq_mul_inv (∑ i, w i), Finset.sum_mul]
  apply sum_congr rfl
  intro i _
  rw [hm]
  rw [← div_eq_mul_inv, ← mul_div_assoc, div_right_comm, mul_div_cancel_right₀ _ (hd i)]

/-- The local ratio for a fresh name includes all known votes on the rim.
    For winners e = -1, for losers e = 1. -/
theorem fresh (m res n q p d e : ℚ) (hr : res ≠ 0) (hp : p ≠ 0)
    (h : n*q = res*m + e*d/2) :
    q / (p * res / n) - m/p = e * (d/p) / (2*res) := by
  field_simp
  linear_combination 2 * p ^ 2 * res * h

/-- Entries corresponding to already visible names can be set to zero. -/
theorem sumCharge {ι : Type*} [Fintype ι] (d e : ι → ℚ) (n g : ℚ)
    (hn : 0 < n) (h : ∀ i, |e i| * n ≤ (5/2) * d i)
    (hd : (∑ i, d i) ≤ 2*g) : (∑ i, |e i|) ≤ 5*g/n := by
  rw [le_div_iff₀ hn, Finset.sum_mul]
  have s := Finset.sum_le_sum (s := univ) (fun i _ => h i)
  rw [← Finset.mul_sum] at s
  linarith

/-- A unit conditional loss bounds the mass removed by the local guard. -/
theorem trim {ι : Type*} [Fintype ι] (bad : Finset ι) (p d : ι → ℚ) (g : ℚ)
    (hn : ∀ i, 0 ≤ d i) (loss : ∀ i ∈ bad, p i ≤ d i)
    (hd : (∑ i, d i) ≤ 2*g) : (∑ i ∈ bad, p i) ≤ 2*g := by
  exact (sum_le_sum loss).trans ((sum_le_sum_of_subset_of_nonneg
    (subset_univ bad) (fun i _ _ => hn i)).trans hd)

#print axioms sumChildren
#print axioms fresh
#print axioms sumCharge
#print axioms trim
end Place
