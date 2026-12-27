import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.Card

/-! Finite raw observation bound in oracle.md (1), with denominators cleared.
At each index the raw positions are deduplicated and padded to d with zeros.
The layer estimate for each fixed r-set enters as an explicit hypothesis.
-/

namespace SwitchAdvice
open Finset

variable {X J : Type*} [DecidableEq X]

private theorem scaledUnion (M : Finset J) (E : J → Finset X) (b z : ℕ)
    (cap : ∀ j ∈ M, b * (E j).card ≤ z) :
    b * (M.biUnion E).card ≤ M.card * z := by
  calc
    _ ≤ b * ∑ j ∈ M, (E j).card := Nat.mul_le_mul_left _ card_biUnion_le
    _ = ∑ j ∈ M, b * (E j).card := mul_sum _ _ _
    _ ≤ ∑ _j ∈ M, z := sum_le_sum cap
    _ = _ := by rw [sum_const]; rfl

/-- The set of large raw observations is small even after taking the union
over the whole menu. On its complement, the index, Q bits and a raw subset
of cardinality below r must distinguish the words. -/
theorem rawTrade (A : Finset X) (M : Finset J) (d r B t a Q : ℕ)
    (raw : J → X → Finset (Fin d)) (gate : J → X → (Fin Q → Bool))
    (pick : X → J) (picks : ∀ x ∈ A, pick x ∈ M)
    (price : M.card ≤ 2^a)
    (layer : ∀ j ∈ M, ∀ s : Finset (Fin d), s.card = r →
      B^r * (A.filter fun x => s ⊆ raw j x).card ≤ t^r * A.card)
    (inj : Set.InjOn (fun x => (pick x, gate (pick x) x, raw (pick x) x)) ↑A) :
    B^r * A.card ≤
      2^a * (d.choose r * (t^r * A.card)) +
      B^r * (2^a * (2^Q * ∑ i ∈ range r, d.choose i)) := by
  let sets (i : ℕ) := powersetCard i (univ : Finset (Fin d))
  have size (i : ℕ) : (sets i).card = d.choose i := by simp [sets]
  let hit (j : J) (s : Finset (Fin d)) := A.filter fun x => s ⊆ raw j x
  let big (j : J) := (sets r).biUnion (hit j)
  let bad := M.biUnion big
  have upper (j : J) (hj : j ∈ M) :
      B^r * (big j).card ≤ d.choose r * (t^r * A.card) := by
    rw [← size]
    exact scaledUnion _ _ _ _ fun s hs => layer j hj s (mem_powersetCard.mp hs).2
  have cost := (scaledUnion M big _ _ upper).trans (Nat.mul_le_mul_right _ price)
  have subset : bad ⊆ A := by
    intro x hx
    obtain ⟨j, _, hj⟩ := mem_biUnion.mp hx
    obtain ⟨s, _, hs⟩ := mem_biUnion.mp hj
    exact (mem_filter.mp hs).1
  let small := (range r).biUnion sets
  have sizeSmall : small.card ≤ ∑ i ∈ range r, d.choose i := by
    have h : small.card ≤ ∑ i ∈ range r, (sets i).card := card_biUnion_le
    simpa only [size] using h
  have good (x : X) (hx : x ∈ A \ bad) : raw (pick x) x ∈ small := by
    obtain ⟨h,hn⟩ := mem_sdiff.mp hx
    have lt : (raw (pick x) x).card < r := by
      by_contra! ge
      obtain ⟨s,hs,hr⟩ := exists_subset_card_eq ge
      exact hn (mem_biUnion.mpr ⟨pick x, picks x h, mem_biUnion.mpr
        ⟨s, mem_powersetCard.mpr ⟨subset_univ _, hr⟩, mem_filter.mpr ⟨h, hs⟩⟩⟩)
    exact mem_biUnion.mpr ⟨_, mem_range.mpr lt, mem_powersetCard.mpr ⟨subset_univ _, rfl⟩⟩
  let records := M ×ˢ ((univ : Finset (Fin Q → Bool)) ×ˢ small)
  have hcard : (A \ bad).card ≤ records.card := by
    refine card_le_card_of_injOn _ ?_ (inj.mono (show (↑(A \ bad) : Set X) ⊆ ↑A from
      fun _ hx => (mem_sdiff.mp hx).1))
    intro x hx
    exact mem_product.mpr ⟨picks x (mem_sdiff.mp hx).1,
      mem_product.mpr ⟨mem_univ _, good x hx⟩⟩
  have eq : records.card = M.card * (2^Q * small.card) := by
    simp [records, Fintype.card_fun]
  rw [eq] at hcard
  have count := hcard.trans (Nat.mul_le_mul price (Nat.mul_le_mul_left _ sizeSmall))
  calc
    _ = B^r * bad.card + B^r * (A \ bad).card := by
      rw [← Nat.left_distrib, Nat.add_comm, card_sdiff_add_card_eq_card subset]
    _ ≤ _ := Nat.add_le_add cost (Nat.mul_le_mul_left _ count)

#print axioms rawTrade
end SwitchAdvice
