import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.Basic
import Mathlib.Data.Fintype.BigOperators

/-! Count concrete components before suppressing their identities.
The weight may be the indicator of any proposed next histogram. -/
namespace SegmentCounts
open Finset
variable {ι κ : Type} [DecidableEq κ]

def pop (s : Finset ι) (key : ι → κ) (a : κ) :=
  (s.filter fun i => key i = a).card

theorem singles [Fintype κ] (s : Finset ι) (key : ι → κ) (w : κ → ℕ) :
    (∑ i ∈ s, w (key i)) = ∑ a, pop s key a * w a := by
  rw [← sum_fiberwise s key (fun i => w (key i))]
  refine sum_congr rfl (fun a _ => ?_)
  exact sum_const_nat (fun i hi => congrArg w (mem_filter.mp hi).2)

section
variable [DecidableEq ι]

theorem remove (s : Finset ι) (key : ι → κ) (i : ι) (hi : i ∈ s) (b : κ) :
    pop (s.erase i) key b = pop s key b - (if key i = b then 1 else 0) := by
  unfold pop
  rw [filter_erase]
  split
  · next h => exact card_erase_of_mem (mem_filter.mpr ⟨hi,h⟩)
  · next h =>
      have no : i ∉ s.filter (fun j => key j = b) :=
        fun mem => h (mem_filter.mp mem).2
      rw [erase_eq_of_not_mem no, Nat.sub_zero]

/-- The first role supplies a tail, the second a head. A piece cannot
supply both. The keys may coincide, including for singleton components. -/
theorem joins [Fintype κ] (s : Finset ι) (key : ι → κ) (w : κ → κ → ℕ) :
    (∑ i ∈ s, ∑ j ∈ s.erase i, w (key i) (key j)) =
      ∑ a, ∑ b, pop s key a * (pop s key b - (if a = b then 1 else 0)) * w a b := by
  let value (a : κ) := ∑ b, (pop s key b - (if a = b then 1 else 0)) * w a b
  calc
    _ = ∑ i ∈ s, value (key i) := by
      refine sum_congr rfl (fun i hi => ?_)
      rw [singles (s.erase i) key (w (key i))]
      simp only [value, remove s key i hi]
    _ = _ := by
      rw [singles s key value]
      simp only [value, mul_sum, mul_assoc]
end

/-- Here the objects are full choices of the second order on one fixed input.
Both orientations count. There is no restriction to adjacent exchanges. -/
theorem disagree (s : Finset ι) (ok : ι → Bool) :
    (∑ i ∈ s, ∑ j ∈ s, if ok i = ok j then 0 else 1 : ℕ) =
      2 * (pop s ok true * (s.card - pop s ok true)) := by
  let f (a b : Bool) := if a = b then 0 else 1
  have total : pop s ok true + pop s ok false = s.card := by
    have h := singles s ok (fun _ => 1)
    simpa [Fintype.sum_bool] using h.symm
  have sub : s.card - pop s ok true = pop s ok false := by omega
  change (∑ i ∈ s, ∑ j ∈ s, f (ok i) (ok j)) = _
  rw [singles s ok (fun a => ∑ j ∈ s, f a (ok j)), sub]
  simp only [singles s ok (f _), Fintype.sum_bool]
  simp [f, two_mul, mul_comm]

#print axioms singles
#print axioms remove
#print axioms joins
#print axioms disagree
end SegmentCounts
