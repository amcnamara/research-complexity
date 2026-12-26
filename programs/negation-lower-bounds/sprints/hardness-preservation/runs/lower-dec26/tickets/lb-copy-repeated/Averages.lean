import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.Basic
import Mathlib.Tactic.Linarith

namespace GroupCounts

open Finset

variable {I R : Type} [Fintype I] [Fintype R]

/-- One row per matching in an integral decomposition. Each column is
    the number of used marked edges in one group of interest. -/
def deficit (x : ℤ) : ℤ := max (2 - x) 0

theorem column (x : R → ℤ) :
    max (2 * (Fintype.card R : ℤ) - ∑ r, x r) 0 ≤ ∑ r, deficit (x r) := by
  refine max_le ?_ (sum_nonneg (fun _ _ => le_max_right ..))
  have h : ∑ r, (2 - x r) ≤ ∑ r, deficit (x r) :=
    sum_le_sum (fun _ _ => le_max_left ..)
  simpa [sum_sub_distrib, mul_comm] using h

theorem average (x : R → I → ℤ) (m : ℤ)
    (hits : ∀ r i, 1 ≤ x r i)
    (rare : ∀ r, 65536 * (∑ i, if x r i = 1 then (1:ℤ) else 0) ≤ m) :
    65536 * (∑ i, max (2 * (Fintype.card R : ℤ) - ∑ r, x r i) 0)
      ≤ Fintype.card R * m := by
  have cmp := sum_le_sum (s := (univ : Finset I)) (fun i _ => column (fun r => x r i))
  refine le_trans (mul_le_mul_of_nonneg_left cmp (by decide : (0:ℤ) ≤ 65536)) ?_
  rw [sum_comm, mul_sum]
  have each (r : R) : 65536 * (∑ i, deficit (x r i)) ≤ m := by
    have count (i : I) : deficit (x r i) = if x r i = 1 then (1:ℤ) else 0 := by
      have := hits r i
      unfold deficit
      split <;> omega
    simpa only [count] using rare r
  simpa using (sum_le_sum (s := (univ : Finset R)) (fun r _ => each r))

/-- Each perturbation has denominator 2Q, with row counts obtained
    by decomposing the two nonnegative degree-2Q edge vectors.
    For support it suffices to bound the total absolute displacement
    over the marked sums. -/
theorem both (pos neg : R → I → ℤ) (m : ℤ) (s c : I → ℤ)
    (hp : ∀ r i, 1 ≤ pos r i) (hn : ∀ r i, 1 ≤ neg r i)
    (rp : ∀ r, 65536 * (∑ i, if pos r i = 1 then (1:ℤ) else 0) ≤ m)
    (rn : ∀ r, 65536 * (∑ i, if neg r i = 1 then (1:ℤ) else 0) ≤ m)
    (pure : ∀ i, (∑ r, pos r i) + (∑ r, neg r i) ≤ 4 * (Fintype.card R : ℤ))
    (lift : ∀ i, (∑ r, pos r i) - (∑ r, neg r i) = 2 * s i)
    (residue : ∀ i, s i % 3 = 2 * c i % 3) :
    65536 * (∑ i, if c i % 3 = 0 then (0:ℤ) else 1) ≤
      2 * ((Fintype.card R : ℤ) * m) := by
  have p := average pos m hp rp
  have n := average neg m hn rn
  have h (i : I) : (if c i % 3 = 0 then (0:ℤ) else 1) ≤
      max (2 * (Fintype.card R : ℤ) - ∑ r, pos r i) 0 +
      max (2 * (Fintype.card R : ℤ) - ∑ r, neg r i) 0 := by
    have := pure i
    have := lift i
    have := residue i
    split <;> omega
  have tot := sum_le_sum (s := (univ : Finset I)) (fun i _ => h i)
  rw [sum_add_distrib] at tot
  linarith

#print axioms column
#print axioms average
#print axioms both

end GroupCounts
