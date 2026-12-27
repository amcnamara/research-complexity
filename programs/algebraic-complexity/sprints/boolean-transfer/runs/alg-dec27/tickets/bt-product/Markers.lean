import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.SDiff

/- Identity (1) on a pair of monomials over any commutative ring.
For characteristic two the correction x - x*x is x + x*x. -/
namespace MarkedTerms
open Finset
variable {I R : Type} [DecidableEq I] [CommRing R]

private theorem split {t c s : Finset I} (x : I → R) (h : t ⊆ c) (hc : c ⊆ s) :
    (∏ i ∈ s \ t, x i) = (∏ i ∈ s \ c, x i) * ∏ i ∈ c \ t, x i := by
  have hd : Disjoint (s \ c) (c \ t) :=
    sdiff_disjoint.mono_right sdiff_subset
  rw [← prod_union hd, sdiff_union_sdiff_cancel hc h]

theorem marked_pair (s u : Finset I) (x : I → R) :
    (∑ t ∈ (s ∩ u).powerset,
        (∏ i ∈ s \ t, x i) * (∏ i ∈ u \ t, x i) * ∏ i ∈ t, (x i - x i * x i))
      = ∏ i ∈ s ∪ u, x i := by
  let c := s ∩ u
  have cs : c ⊆ s := inter_subset_left
  have cu : c ⊆ u := inter_subset_right
  calc
    _ = ((∏ i ∈ s \ c, x i) * ∏ i ∈ u \ c, x i) *
        ∑ t ∈ c.powerset, (∏ i ∈ t, (x i - x i * x i)) *
          ∏ i ∈ c \ t, (x i * x i) := by
      rw [mul_sum]
      apply sum_congr rfl
      intro t ht
      have htc : t ⊆ c := mem_powerset.mp ht
      rw [split x htc cs, split x htc cu, prod_mul_distrib]
      ac_rfl
    _ = ((∏ i ∈ s \ c, x i) * ∏ i ∈ u \ c, x i) * ∏ i ∈ c, x i := by
      rw [← prod_add (fun i => x i - x i * x i) (fun i => x i * x i)]
      simp
    _ = _ := by
      have h : s \ c = s \ u := by
        ext i
        simp [c]
      rw [mul_assoc, prod_sdiff cu, h, ← prod_union sdiff_disjoint, sdiff_union_self_eq_union]

#print axioms MarkedTerms.marked_pair
end MarkedTerms
