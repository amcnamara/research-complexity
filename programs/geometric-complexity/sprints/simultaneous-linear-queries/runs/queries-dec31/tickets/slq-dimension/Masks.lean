import Mathlib.LinearAlgebra.Pi

import Mathlib.Algebra.Order.BigOperators.Group.Finset

import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Image
import Mathlib.LinearAlgebra.Span.Basic
import Mathlib.Tactic.Abel

namespace CommonList
open Finset Submodule
variable {F V : Type*} [Field F] [AddCommGroup V] [Module F V]
  {ι κ : Type*}

noncomputable def selected (v : ι → V) (s : Finset ι) : Submodule F V :=
  span F (v '' (s : Set ι))

/-- Recover original generators by including a common spanning set for the changes. -/
theorem unmask [DecidableEq κ] (v : ι → V) (z : κ → V) (f : ι → κ) (s : Finset ι)
    (r : Finset κ) (H : Submodule F V) (hr : H ≤ selected z r)
    (hz : ∀ i, z (f i) - v i ∈ H) :
    ∃ t : Finset κ, t.card ≤ s.card + r.card ∧
      selected (F := F) v s ≤ selected z t := by
  refine ⟨s.image f ∪ r,(card_union_le _ _).trans (Nat.add_le_add_right card_image_le _),?_⟩
  apply span_le.mpr
  rintro _ ⟨i,hi,rfl⟩
  have h1 : selected (F := F) z r ≤ selected z (s.image f ∪ r) := by
    exact span_mono (Set.image_mono (show (r : Set κ) ⊆ ↑(s.image f ∪ r) from
      fun _ h => mem_union_right _ h))
  have h2 : z (f i) ∈ selected (F := F) z (s.image f ∪ r) :=
    subset_span ⟨f i, mem_union_left _ (mem_image_of_mem f hi),rfl⟩
  simpa using (selected (F := F) z (s.image f ∪ r)).sub_mem h2 (h1 (hr (hz i)))

/-- The full span of the new list lies in the old span plus the correction space. -/
theorem maskedSpan [DecidableEq ι] (v : ι → V) (z : κ → V) (f : κ → ι) (t : Finset κ)
    (H : Submodule F V) (hz : ∀ i, z i - v (f i) ∈ H) :
    selected z t ≤ selected v (t.image f) ⊔ H := by
  apply span_le.mpr
  rintro _ ⟨i,hi,rfl⟩
  exact mem_sup.mpr ⟨v (f i),subset_span ⟨f i,mem_image_of_mem f hi,rfl⟩,
    _, hz i, by abel⟩

/-- Transversality can be checked one output column at a time, uniformly
    over the possible queries. -/
theorem strip {J : Type*} (H K : Submodule F V) (C : J → Submodule F V)
    (sep : ∀ j, Disjoint H (K ⊔ C j)) (x : J → V)
    (hx : ∀ j, x j ∈ C j) (h : ∀ j, x j ∈ K ⊔ H) :
    ∀ j, x j ∈ K := by
  intro j
  obtain ⟨k,hk,z,hz,hkz⟩ := mem_sup.mp (h j)
  have hn : z ∈ K ⊔ C j := mem_sup.mpr ⟨-k,K.neg_mem hk,x j,hx j,by rw [← hkz]; abel⟩
  have he := disjoint_def.mp (sep j) z hz hn
  simpa [← hkz,he] using hk

#print axioms unmask
#print axioms maskedSpan
#print axioms strip
end CommonList

namespace CommonList
open Finset
variable {F V : Type*} [Field F] [AddCommGroup V] [Module F V]
variable {ι κ : Type*} [Fintype ι] [DecidableEq κ]

/-- A linear map injective on vectors of support at most u preserves
    independence of sparse rows when the union bound fits in u. -/
theorem sparseRows (u b : ℕ) (hb : Fintype.card ι * b ≤ u)
    (L : (κ → F) →ₗ[F] V)
    (hL : ∀ s : Finset κ, s.card ≤ u → ∀ v : κ → F, (∀ j, j ∉ s → v j = 0) → L v = 0 → v = 0)
    (v : ι → κ → F) (s : ι → Finset κ) (hs : ∀ i, (s i).card ≤ b)
    (hv : ∀ i j, j ∉ s i → v i j = 0)
    (hi : ∀ c : ι → F, (∑ i, c i • v i) = 0 → ∀ i, c i = 0)
    (c : ι → F) (hc : (∑ i, c i • L (v i)) = 0) : ∀ i, c i = 0 := by
  apply hi
  apply hL (univ.biUnion s)
  · refine card_biUnion_le.trans ?_
    calc
      _ ≤ ∑ _i : ι, b := sum_le_sum fun i _ => hs i
      _ ≤ u := by simpa using hb
  · intro j hj
    rw [Finset.sum_apply]
    refine sum_eq_zero ?_
    intro i _
    have h : j ∉ s i := fun hij => hj (mem_biUnion.mpr ⟨i,mem_univ _,hij⟩)
    simp [hv i j h]
  · simpa only [map_sum,map_smul] using hc

#print axioms sparseRows
end CommonList
