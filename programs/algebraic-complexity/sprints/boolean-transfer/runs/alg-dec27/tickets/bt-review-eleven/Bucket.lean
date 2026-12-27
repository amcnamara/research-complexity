import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.CharP.Two
import Mathlib.Data.Finset.Interval

/- Test a Boolean monomial on a union of buckets from a given mask.
   Repeated bucket names in the monomial count just once. -/
namespace BucketMask
open Finset
variable {ι β K : Type*} [DecidableEq ι] [DecidableEq β]
variable [CommRing K] [CharP K 2]

def take (a : Finset ι) (c : ι → β) (v : Finset β) : Finset ι :=
  a.filter fun i => c i ∈ v

omit [DecidableEq ι] in
theorem take_iff (s a : Finset ι) (c : ι → β) (v : Finset β) :
    s ⊆ take a c v ↔ s ⊆ a ∧ s.image c ⊆ v := by
  constructor
  · intro h
    exact ⟨fun _ hi => (mem_filter.mp (h hi)).1, image_subset_iff.mpr
      (fun _ hi => (mem_filter.mp (h hi)).2)⟩
  · rintro ⟨ha, hv⟩ i hi
    exact mem_filter.mpr ⟨ha hi, hv (mem_image_of_mem _ hi)⟩

theorem inner (w u : Finset β) :
    (∑ v ∈ u.powerset, if w ⊆ v then (1 : K) else 0) =
      if w = u then 1 else 0 := by
  by_cases h : w ⊆ u
  · have hset : u.powerset.filter (fun v => w ⊆ v) = Icc w u := by
      ext v
      rw [mem_filter, mem_powerset, mem_Icc, and_comm]
      rfl
    rw [← sum_filter, hset, sum_const, card_Icc_finset h,
      nsmul_one, Nat.cast_pow, Nat.cast_ofNat, CharTwo.two_eq_zero]
    by_cases he : w = u
    · simp [he]
    have hlt := card_lt_card (Finset.ssubset_iff_subset_ne.mpr ⟨h, he⟩)
    rw [if_neg he, zero_pow (by omega)]
  · rw [if_neg (show w ≠ u from fun he => h (he ▸ Subset.refl w))]
    exact sum_eq_zero fun v hv => if_neg fun hw => h (hw.trans (mem_powerset.mp hv))

/-- One refinement preserves every monomial using at most t mask bits. -/
theorem moment (a s : Finset ι) (c : ι → β) (all : Finset β) (t : ℕ)
    (hc : ∀ i ∈ a, c i ∈ all) (hs : s.card ≤ t) :
    (∑ u ∈ all.powerset.filter (fun u => u.card ≤ t),
      ∑ v ∈ u.powerset, if s ⊆ take a c v then (1 : K) else 0) =
        if s ⊆ a then 1 else 0 := by
  simp_rw [take_iff]
  by_cases h : s ⊆ a
  · have hw : s.image c ∈ all.powerset.filter (fun u => u.card ≤ t) :=
      mem_filter.mpr ⟨mem_powerset.mpr (image_subset_iff.mpr fun i hi => hc i (h hi)),
        card_image_le.trans hs⟩
    simp only [h, true_and, inner, if_true]
    simp [hw]
  · simp [h]

#print axioms BucketMask.moment
end BucketMask
