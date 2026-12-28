import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Finset.Union
import Mathlib.Tactic.Linarith

namespace Addresses
open Finset

theorem total (sources : Finset ℕ) (H : ℕ → Finset ℕ) (cap : ℕ)
    (small : ∀ e ∈ sources, (H e).card ≤ cap) :
    (sources.biUnion H).card ≤ sources.card*cap := by
  calc
    _ ≤ ∑ e ∈ sources, (H e).card := card_biUnion_le
    _ ≤ ∑ _e ∈ sources, cap := sum_le_sum small
    _ = _ := by simp

theorem pack (n : ℕ) :
    (2:ℕ)^((3*n+4)/5)*2^(13*n/25) ≤ 2^((n+7)/8)*(8*2^n) := by
  rw [show (8:ℕ) = 2^3 from rfl, ← pow_add, ← pow_add, ← pow_add]
  exact Nat.pow_le_pow_right (by decide) (by omega)

-- Each nonpadding index has its own majority label. On an untested
-- index default to zero. The cover is required only for the high set.
theorem decode (H S L Y : Finset ℕ)
    (cover : H ⊆ L)
    (one : ∀ i ∈ L, i ∈ H → i ∈ Y)
    (zero : ∀ i ∈ L, i ∉ S → i ∉ Y) :
    H ⊆ L ∩ Y ∧ L ∩ Y ⊆ S := by
  constructor
  · exact fun i hi => mem_inter.mpr ⟨cover hi,one i (cover hi) hi⟩
  · intro i hi
    by_contra bad
    exact zero i (mem_inter.mp hi).1 bad (mem_inter.mp hi).2

-- A deterministic choice can be followed by an incomplete computation
-- on some words. This can shrink, but cannot enlarge, the high set.
theorem qualifies (H : Finset ℕ) (p : ℕ) (only : ∀ i ∈ H, i = p) :
    H.card ≤ 1 :=
  card_le_one.mpr (fun i hi j hj => (only i hi).trans (only j hj).symm)

-- The address array is strictly increasing until it reaches padding N.
-- The first b slots are their own indices. The next slot, if any, skips b.
theorem missing (N L b : ℕ) (a : ℕ → ℕ) (short : L < N) (le : b ≤ L)
    (order : ∀ i j, i < j → j < L → a i < a j ∨ a j = N)
    (before : ∀ i < b, a i = i) (after : b < L → b < a b) :
    b < N ∧ b ∉ (range L).image a := by
  refine ⟨by omega, ?_⟩
  intro h
  obtain ⟨i,hi,e⟩ := mem_image.mp h
  have il := mem_range.mp hi
  rcases lt_trichotomy i b with lt|eq|gt
  · have := before i lt
    omega
  · subst i
    have := after il
    omega
  · have ax := order b i gt il
    have := after (gt.trans il)
    -- When the first skipped slot is padding all later ones must also be.
    rcases ax with ax|ax
    · omega
    · omega

theorem halve (l m r : ℕ) (gap : l+1 < r) (mid : m = (l+r)/2) :
    l < m ∧ m < r ∧ m-l ≤ (r-l+1)/2 ∧ r-m ≤ (r-l+1)/2 := by omega

#print axioms total
#print axioms pack
#print axioms decode
#print axioms qualifies
#print axioms missing
#print axioms halve
end Addresses
