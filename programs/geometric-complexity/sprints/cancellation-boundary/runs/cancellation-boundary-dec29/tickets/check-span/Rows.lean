import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.LinearIndependent.Lemmas
import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Fintype.Sum
import Mathlib.Data.Fintype.Prod

namespace SpanCheck
open Finset Module
variable {V C R : Type} [AddCommGroup V] [Module ℝ V]

/-- Here C indexes all contrasts, including the choices of both labels.
    Maximality in the quotient pays only for the deleted endpoints. -/
theorem untouched [Fintype C] [Fintype R] [DecidableEq R]
    (W : Submodule ℝ V) (v : C → V) (ends : C → Finset R)
    (pair : ∀ c, (ends c).card = 2) (q : ℕ)
    (no : ∀ s : Finset C, s.card = q → (s : Set C).PairwiseDisjoint ends →
      ¬LinearIndepOn ℝ (W.mkQ ∘ v) (s : Set C)) :
    ∃ s : Finset C, ∃ H : Finset R, H.card = Fintype.card R - 2*(q-1) ∧
      (∀ i ∈ s, Disjoint H (ends i)) ∧
      ∀ j, ends j ⊆ H → W.mkQ (v j) ∈ Submodule.span ℝ (W.mkQ '' (v '' (s : Set C))) := by
  classical
  let f := W.mkQ ∘ v
  let ok (s : Finset C) := (s : Set C).PairwiseDisjoint ends ∧ LinearIndepOn ℝ f (s : Set C)
  let candidates := (univ : Finset C).powerset.filter ok
  have empty : ∅ ∈ candidates := by simp [candidates,ok]
  obtain ⟨s,mem,big⟩ := exists_max_image candidates card ⟨∅,empty⟩
  have good : ok s := (mem_filter.mp mem).2
  have size : s.card < q := by
    by_contra! large
    obtain ⟨t,st,ct⟩ := exists_subset_card_eq large
    exact no t ct (fun i hi j hj => good.1 (st hi) (st hj)) (good.2.mono st)
  have nt : (s.biUnion ends).card ≤ 2*(q-1) := calc
    _ ≤ ∑ i ∈ s, (ends i).card := card_biUnion_le
    _ = s.card * 2 := by simp [pair]
    _ ≤ _ := by omega
  have avail : Fintype.card R - 2*(q-1) ≤ (s.biUnion ends)ᶜ.card := by
    rw [card_compl]
    exact Nat.sub_le_sub_left nt _
  obtain ⟨H,free,sz⟩ := exists_subset_card_eq avail
  have sep (i) (hi : i ∈ s) : Disjoint H (ends i) := by
    refine disjoint_left.mpr ?_
    intro r hr hr'
    exact mem_compl.mp (free hr) (mem_biUnion.mpr ⟨i,hi,hr'⟩)
  refine ⟨s,H,sz,sep,?_⟩
  intro j hj
  rw [Set.image_image]
  change f j ∈ Submodule.span ℝ (f '' (s : Set C))
  by_contra outside
  have ne : j ∉ s := fun h => outside (Submodule.subset_span ⟨j,h,rfl⟩)
  have more : insert j s ∈ candidates := by
    refine mem_filter.mpr ⟨mem_powerset.mpr (subset_univ _),?_⟩
    unfold ok
    rw [coe_insert,Set.pairwiseDisjoint_insert,linearIndepOn_insert (show j ∉ (s : Set C) from ne)]
    exact ⟨⟨good.1,fun i hi _ => (sep i hi).mono_left hj⟩,good.2,outside⟩
  have bound := big _ more
  rw [card_insert_of_not_mem ne] at bound
  omega

/-- Read only pair coordinates and nonreference exits on the untouched
    rows. Every discarded contrast reads as zero. Corrections by their
    span therefore preserve all chart coordinates simultaneously. -/
theorem supported [FiniteDimensional ℝ V] {I : Type} [Fintype I] [DecidableEq I]
    (W : Submodule ℝ V) (discarded : Set V) (read : V →ₗ[ℝ] (I → ℝ))
    (vanish : ∀ x ∈ discarded, read x = 0)
    (chart : ∀ i : I, ∃ v, read v = Pi.single i 1 ∧
      W.mkQ v ∈ Submodule.span ℝ (W.mkQ '' discarded)) :
    Fintype.card I ≤ finrank ℝ W := by
  have kill : Submodule.span ℝ discarded ≤ LinearMap.ker read :=
    Submodule.span_le.mpr (fun x hx => vanish x hx)
  let proj := read.comp W.subtype
  have lifts (i : I) : ∃ w : W, proj w = Pi.basisFun ℝ I i := by
    obtain ⟨v,hv,charged⟩ := chart i
    rw [← Submodule.map_span] at charged
    obtain ⟨y,hy,eq⟩ := charged
    have sub : v - y ∈ W := (Submodule.Quotient.eq W).mp eq.symm
    refine ⟨⟨v-y,sub⟩,?_⟩
    have zero : read y = 0 := kill hy
    change read (v-y) = _
    rw [map_sub,hv,zero,sub_zero,Pi.basisFun_apply]
  choose lift hl using lifts
  have indep : LinearIndependent ℝ lift := by
    apply LinearIndependent.of_comp proj
    rw [show proj ∘ lift = (Pi.basisFun ℝ I : I → I → ℝ) from funext hl]
    exact (Pi.basisFun ℝ I).linearIndependent
  exact indep.fintype_card_le_finrank

abbrev RowPair (h : ℕ) := ↥((univ : Finset (Fin h)).powersetCard 2)
abbrev Chart (h m : ℕ) := RowPair h ⊕ (Fin h × Fin (m-1))

/-- A reference contrast reads as a pair unit. Subtracting two
    contrasts that differ by one fallback reads as an exit unit. -/
theorem dimension [FiniteDimensional ℝ V] {h m : ℕ}
    (W : Submodule ℝ V) (removed kept : Set V) (read : V →ₗ[ℝ] (Chart h m → ℝ))
    (vanish : ∀ x ∈ removed, read x = 0)
    (pay : ∀ x ∈ kept, W.mkQ x ∈ Submodule.span ℝ (W.mkQ '' removed))
    (pairs : ∀ i : RowPair h, ∃ x ∈ kept, read x = Pi.single (.inl i) 1)
    (exits : ∀ i : Fin h × Fin (m-1), ∃ x ∈ kept, ∃ y ∈ kept,
      read x - read y = Pi.single (.inr i) 1) :
    h.choose 2 + h*(m-1) ≤ finrank ℝ W := by
  have count : Fintype.card (Chart h m) = h.choose 2 + h*(m-1) := by
    simp [Chart, RowPair, Fintype.card_coe, card_powersetCard]
  rw [← count]
  apply supported W removed read vanish
  rintro (i | i)
  · obtain ⟨x,hx,eq⟩ := pairs i
    exact ⟨x,eq,pay x hx⟩
  · obtain ⟨x,hx,y,hy,eq⟩ := exits i
    refine ⟨x-y,by rwa [map_sub],?_⟩
    rw [map_sub]
    exact Submodule.sub_mem _ (pay x hx) (pay y hy)

#print axioms dimension
#print axioms untouched
#print axioms supported
end SpanCheck
