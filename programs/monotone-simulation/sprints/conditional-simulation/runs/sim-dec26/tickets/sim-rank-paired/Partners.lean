import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic

/-! Two deterministic steps in the partner exposure argument. -/
namespace StarPartners
open Finset

/-- The row sets are sets of PRESENT EDGES, including the one shared bit.
Their union implements the OR extension. If an earlier fresh deletion is
no better than the proposed one, the pair value survives even with
arbitrary further additions to the frozen partner. -/
theorem preserve {E : Type} [DecidableEq E] (f : Finset E → ℝ)
    (incr : Monotone f) (old now T T' : Finset E)
    (growth : old ⊆ now) (other : T ⊆ T') (z e : E) (fresh : z ∉ old)
    (order : f (now.erase z ∪ T) ≤ f (now.erase e ∪ T)) :
    f (old ∪ T) ≤ f (now.erase e ∪ T') := by
  have h : old ⊆ now.erase z := fun i hi =>
    mem_erase.mpr ⟨fun eq => fresh (eq ▸ hi), growth hi⟩
  exact (incr (union_subset_union h (Subset.refl T))).trans
    (order.trans (incr (union_subset_union (Subset.refl _) other)))

/-- Average a conditional joint bound over independent intersection data.
The residual event can depend on the whole intersection tuple. It is
the product upper bound that must use only one coordinate at a time. -/
theorem expose {I : Type} [DecidableEq I] [Fintype I] {X : I → Type} [∀ i, Fintype (X i)]
    (p u : ∀ i, X i → ℝ) (joint : (∀ i, X i) → ℝ) (a : ℝ)
    (p0 : ∀ i x, 0 ≤ p i x) (u0 : ∀ i x, 0 ≤ u i x)
    (step : ∀ x, joint x ≤ ∏ i, u i (x i))
    (row : ∀ i, ∑ x, p i x * u i x ≤ a) :
    ∑ x : (∀ i, X i), (∏ i, p i (x i)) * joint x ≤ a ^ Fintype.card I := by
  classical
  calc
    _ ≤ ∑ x : (∀ i, X i), (∏ i, p i (x i)) * ∏ i, u i (x i) := by
      exact sum_le_sum fun x _ =>
        mul_le_mul_of_nonneg_left (step x) (prod_nonneg fun i _ => p0 i (x i))
    _ = ∏ i, ∑ x, p i x * u i x := by
      rw [Fintype.prod_sum]
      exact sum_congr rfl fun _ _ => prod_mul_distrib.symm
    _ ≤ ∏ _i : I, a := by
      exact prod_le_prod (fun i _ =>
        sum_nonneg fun x _ => mul_nonneg (p0 i x) (u0 i x)) (fun i _ => row i)
    _ = _ := by simp

#print axioms preserve
#print axioms expose
end StarPartners
