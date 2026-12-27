import Mathlib.Combinatorics.Pigeonhole

/-! Counting estimates for the smallest possible cost at a prescribed density. -/
namespace Extremes
open Finset

/-- Count incidences of missing sites with translated subtriangles in both orders.
    Use threshold b+1 in place of b to get a non-strict bound b. -/
theorem incidence {U V : Type} (apices : Finset U) (holes : Finset V)
    (f : U → V → ℕ) (area b : ℕ)
    (localBound : ∀ y ∈ holes, ∑ x ∈ apices, f x y ≤ area)
    (budget : #holes * area < #apices * b) :
    ∃ x ∈ apices, ∑ y ∈ holes, f x y < b := by
  apply exists_lt_of_sum_lt
  rw [sum_comm]
  calc
    _ ≤ ∑ _y ∈ holes, area := sum_le_sum localBound
    _ < ∑ _x ∈ apices, b := by simpa using budget

/-- Enough translations for side at most half the original. -/
theorem count (n h : ℕ) (small : 2*h ≤ n) :
    n*(n+1) ≤ 4*((n-h+1)*(n-h+2)) := by
  calc
    _ ≤ (2*(n-h+1))*(2*(n-h+2)) := Nat.mul_le_mul (by omega) (by omega)
    _ = (2*2)*((n-h+1)*(n-h+2)) := by ac_rfl
    _ = _ := rfl

theorem spacing (N s : ℕ) : N / (N/(s+1)+1) ≤ s := by
  have h := Nat.div_add_mod N (s+1)
  have r := Nat.mod_lt N (show 0 < s+1 from Nat.succ_pos s)
  apply Nat.le_of_lt_succ
  change N / (N/(s+1)+1) < s+1
  rw [Nat.div_lt_iff_lt_mul (Nat.succ_pos _), Nat.mul_succ]
  omega

/-- The branch below a departure from the diagonal has no forward
    neighbor in the next column of the comb. -/
theorem strand (x t : ℕ) (even : x % 2 = 0) (off : x < t) :
    ¬ ((x+1) % 2 = 0 ∨ x+1 = t+1) := by omega

#print axioms incidence
#print axioms count
#print axioms spacing
#print axioms strand
end Extremes
