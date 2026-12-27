import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/- A monomial has a local degree in each path mask. A product of
   increments can be discarded uniformly above the total degree. -/
namespace PathMasks
open Finset
variable {ι τ A K : Type*} [Fintype ι] [DecidableEq ι] [Fintype τ] [CommSemiring K]

theorem truncate (w : τ → ℕ) (u : ι → ℕ) (v : ι → τ → K) (D : ℕ)
    (deg : ∑ i, u i ≤ D) (kill : ∀ i j, u i < w j → v i j = 0) :
    (∏ i, ∑ j, v i j) =
      ∑ p ∈ (univ : Finset (ι → τ)).filter (fun p => (∑ i, w (p i)) ≤ D),
        ∏ i, v i (p i) := by
  rw [Fintype.prod_sum (κ := fun _ => τ) v]
  symm
  apply sum_subset (filter_subset _ _)
  intro p hp h
  by_contra hn
  apply h
  refine mem_filter.mpr ⟨hp, le_trans (sum_le_sum ?_) deg⟩
  intro i hi
  exact le_of_not_gt (fun hlt => hn (prod_eq_zero hi (kill i (p i) hlt)))

/-- The same retained profiles work across all entries and all their monomials. -/
theorem common (w : τ → ℕ) (terms : Finset A) (u : A → ι → ℕ)
    (v : A → ι → τ → K) (D : ℕ)
    (deg : ∀ a ∈ terms, ∑ i, u a i ≤ D)
    (kill : ∀ a ∈ terms, ∀ i j, u a i < w j → v a i j = 0) :
    (∑ a ∈ terms, ∏ i, ∑ j, v a i j) =
      ∑ p ∈ (univ : Finset (ι → τ)).filter (fun p => (∑ i, w (p i)) ≤ D),
        ∑ a ∈ terms, ∏ i, v a i (p i) := by
  rw [sum_comm (s := (univ : Finset (ι → τ)).filter _)]
  exact sum_congr rfl fun a ha => truncate w (u a) (v a) D (deg a ha) (kill a ha)

#print axioms PathMasks.common
end PathMasks
