import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Image

/-! Conditional multiplication in the exponential bounds. X is a finite set
of full sample paths. Rows of hist i are the possible histories just before
step i. They may include deletions and any data revealed before this step. -/
namespace RoundCost
open Finset

/-- If each multiplier, including its predictable compensation, averages
at most one in each history, the product averages at most one. The weights
need not be uniform or even normalized. No independence is required. -/
theorem accumulated {X A F : Type} [DecidableEq A] [CommSemiring F]
    [PartialOrder F] [IsOrderedRing F]
    (paths : Finset X) (w : X → F) (hist : ℕ → X → A) (f : ℕ → X → F)
    (nonneg : ∀ i x, 0 ≤ f i x)
    (past : ∀ i x y, hist i x = hist i y → ∀ j < i, f j x = f j y)
    (each : ∀ i a,
      ∑ x ∈ paths.filter (fun x => hist i x = a), w x * f i x ≤
      ∑ x ∈ paths.filter (fun x => hist i x = a), w x)
    (k : ℕ) :
    ∑ x ∈ paths, w x * ∏ j ∈ range k, f j x ≤ ∑ x ∈ paths, w x := by
  induction k with
  | zero => simp
  | succ k ih =>
    apply le_trans _ ih
    have maps : ∀ x ∈ paths, hist k x ∈ paths.image (hist k) :=
      fun _ => mem_image_of_mem _
    rw [← sum_fiberwise_of_maps_to maps (fun x => w x * ∏ j ∈ range (k+1), f j x),
        ← sum_fiberwise_of_maps_to maps (fun x => w x * ∏ j ∈ range k, f j x)]
    apply sum_le_sum
    intro a ha
    obtain ⟨y, _, rfl⟩ := mem_image.mp ha
    let slice := paths.filter (fun x => hist k x = hist k y)
    let p (x : X) := ∏ j ∈ range k, f j x
    have fixed : ∀ x ∈ slice, p x = p y := by
      intro x hx
      apply prod_congr rfl
      exact fun j hj => past k x y (mem_filter.mp hx).2 j (mem_range.mp hj)
    have pos : 0 ≤ p y := prod_nonneg fun i _ => nonneg i y
    calc
      ∑ x ∈ slice, w x * ∏ j ∈ range (k+1), f j x =
          (∑ x ∈ slice, w x * f k x) * p y := by
        rw [sum_mul]
        apply sum_congr rfl
        intro x hx
        rw [prod_range_succ, ← fixed x hx, mul_comm (p x), mul_assoc]
      _ ≤ (∑ x ∈ slice, w x) * p y :=
        mul_le_mul_of_nonneg_right (each _ _) pos
      _ = ∑ x ∈ slice, w x * p x := by
        rw [sum_mul]
        exact sum_congr rfl fun x hx => congrArg (w x * ·) (fixed x hx).symm

#print axioms accumulated
end RoundCost
