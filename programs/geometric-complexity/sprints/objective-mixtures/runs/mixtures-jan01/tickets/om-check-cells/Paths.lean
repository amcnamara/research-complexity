import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.EquivFin
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-! An alternative gain certificate for the chain of disjoint boxes.
One fixed path and its reversal suffice. -/
namespace CellReview
open Finset
variable {A B C : Type*}
abbrev Atom (A B C : Type*) := A × B × C

noncomputable def even (x y : Atom A B C) (h : Atom A B C → ℝ) :=
  (h x + h (x.1,y.2.1,y.2.2) + h (y.1,x.2.1,y.2.2) + h (y.1,y.2.1,x.2.2)) / 4

noncomputable def dropH (h : Atom A B C → ℝ) (x y : Atom A B C) :=
  4*(even x y h - even y x h)

/-- Switching the target parity of a connector changes only its last
pure height in expectation, even with the source held fixed. -/
theorem shift_target (h : Atom A B C → ℝ) (x a b : Atom A B C) :
    even a b (dropH h x) = even b a (dropH h x) - dropH h a b / 4 := by
  unfold dropH even
  ring

noncomputable def link (h : Atom A B C → ℝ) (a b c d : Atom A B C) :=
  even b a (fun x => even c d (dropH h x))

theorem reversed (h : Atom A B C → ℝ) (a b c d : Atom A B C) :
    link h a b c d + link h c d a b = -(dropH h a b + dropH h c d)/4 := by
  unfold link
  simp_rw [shift_target h _ c d, shift_target h _ a b]
  unfold even
  unfold dropH
  ring

/-- The two lightest boxes are the endpoints. There are n edges joining
n+1 boxes. first and last are the mean initial connector drops. -/
theorem path_bound (n : ℕ) (m f g : ℕ → ℝ) (first last S : ℝ)
    (hm : ∀ i ≤ n, 0 ≤ m i)
    (hs : ∑ i ∈ range (n+1), m i = S)
    (endpoints : m 0 + m n ≤ 2*S/65536)
    (one : -m 0 ≤ first) (two : -m n ≤ last)
    (pair : ∀ i < n, f i + g i = -(m i+m (i+1))/4) :
    (3/4-1/65536)*S ≤
      max (S + first + ∑ i ∈ range n, f i) (S + last + ∑ i ∈ range n, g i) := by
  have tot : (∑ i ∈ range n, f i) + (∑ i ∈ range n, g i) =
      -((∑ i ∈ range n, m i) + ∑ i ∈ range n, m (i+1))/4 := by
    rw [← sum_add_distrib, ← sum_add_distrib, ← sum_neg_distrib, div_eq_mul_inv, sum_mul]
    exact sum_congr rfl fun i hi => by rw [pair i (mem_range.mp hi), div_eq_mul_inv]
  have left := sum_range_succ m n
  have right := sum_range_succ' m n
  apply le_max_iff.mpr
  rcases le_total (S+first+∑ i ∈ range n, f i) (S+last+∑ i ∈ range n, g i) with h|h
  · right; linarith [hm 0 (Nat.zero_le _),hm n le_rfl]
  · left; linarith [hm 0 (Nat.zero_le _),hm n le_rfl]

/-- Local deficits telescope even when several intermediate drops are negative.
z is the deficit of the token passed along, bg the three fixed even deficits,
and rest the unused odd deficits. -/
theorem pay_path (n : ℕ) (z bg rest gain : ℕ → ℝ)
    (step : ∀ i < n, z i+bg i = gain i + z (i+1) + rest i)
    (nonneg : ∀ i < n, 0 ≤ rest i) (last : 0 ≤ z n) :
    ∑ i ∈ range n, gain i ≤ z 0 + ∑ i ∈ range n, bg i := by
  have h : (∑ i ∈ range n, gain i) ≤ ∑ i ∈ range n, (bg i + (z i-z (i+1))) :=
    sum_le_sum fun i hi => by linarith [step i (mem_range.mp hi), nonneg i (mem_range.mp hi)]
  rw [sum_add_distrib,sum_range_sub'] at h
  linarith

#print axioms shift_target
#print axioms reversed
#print axioms path_bound
#print axioms pay_path

end CellReview
