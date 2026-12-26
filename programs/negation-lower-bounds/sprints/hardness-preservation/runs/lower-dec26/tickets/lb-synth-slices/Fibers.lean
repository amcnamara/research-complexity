import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Real.Basic

/- For each mask, the restriction fibers are indexed by the fixed bits.
On any fiber forcing truth the only possible negative mass is loss.
All masses here are unnormalized. -/
namespace SliceTest
open Finset

variable {X Y M : Type} [Fintype X] [Fintype Y] [Fintype M] [DecidableEq Y]

def mass (f : X → Y) (u : X → ℝ) (y : Y) : ℝ := ∑ x with f x = y, u x

def bias (f : X → Y) (u v : X → ℝ) : ℝ :=
  ∑ y, |mass f u y - mass f v y|

lemma total (f : X → Y) (u : X → ℝ) : ∑ y, mass f u y = ∑ x, u x := by
  exact sum_fiberwise_of_maps_to (s := univ) (t := univ) (g := f)
    (fun _ _ => mem_univ _) u

/-- A detector for complete positive fibers can be adaptive. -/
theorem oneMask (f : X → Y) (u v hits loss : X → ℝ)
    (hpos : ∀ x, hits x ≤ u x) (nn : ∀ x, 0 ≤ loss x)
    (clean : ∀ x, 0 < hits x → ∀ x', f x' = f x → v x' ≤ loss x') :
    ∑ x, hits x ≤ bias f u v + ∑ x, loss x := by
  rw [← total f hits, ← total f loss, bias, ← sum_add_distrib]
  apply sum_le_sum
  intro y _
  by_cases h : ∃ x, f x = y ∧ 0 < hits x
  · obtain ⟨x, rfl, hx⟩ := h
    have a : mass f hits (f x) ≤ mass f u (f x) :=
      sum_le_sum (fun i _ => hpos i)
    have b : mass f v (f x) ≤ mass f loss (f x) :=
      sum_le_sum (fun i hi => clean x hx i (mem_filter.mp hi).2)
    exact a.trans ((sub_le_iff_le_add.mp (le_abs_self _)).trans
      (add_le_add_left b _))
  · have a : mass f hits y ≤ 0 :=
      sum_nonpos (fun i hi => le_of_not_gt (fun p => h ⟨i, (mem_filter.mp hi).2, p⟩))
    exact a.trans (add_nonneg (abs_nonneg _) (sum_nonneg (fun i _ => nn i)))

/-- If every required positive is detected with probability at least z,
the expected absolute fiber imbalance plus negative loss pays for them. -/
theorem allMasks (f : M → X → Y) (u v winners loss : X → ℝ)
    (hits : M → X → ℝ) (w : M → ℝ) (z : ℝ)
    (wn : ∀ i, 0 ≤ w i) (wt : ∑ i, w i = 1)
    (hpos : ∀ i x, hits i x ≤ u x) (nn : ∀ x, 0 ≤ loss x)
    (clean : ∀ i x, 0 < hits i x → ∀ x', f i x' = f i x → v x' ≤ loss x')
    (rate : ∀ x, z * winners x ≤ ∑ i, w i * hits i x) :
    z * (∑ x, winners x) ≤ (∑ i, w i * bias (f i) u v) + ∑ x, loss x := by
  rw [mul_sum]
  apply (sum_le_sum (fun x _ => rate x)).trans
  rw [sum_comm]
  have aux (i : M) : ∑ x, w i * hits i x ≤
      w i * bias (f i) u v + w i * (∑ x, loss x) := by
    rw [← mul_sum, ← mul_add]
    exact mul_le_mul_of_nonneg_left (oneMask (f i) u v (hits i) loss
      (hpos i) nn (clean i)) (wn i)
  have h := sum_le_sum (s := univ) (fun i _ => aux i)
  rw [sum_add_distrib, ← sum_mul, wt, one_mul] at h
  exact h

#print axioms total
#print axioms oneMask
#print axioms allMasks
end SliceTest
