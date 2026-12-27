import Mathlib.Combinatorics.Hall.Finite
import Mathlib.Data.Finset.Powerset

open Finset

namespace SixGraph

-- k distinct edges on n incident vertices violate Hall's inequality.
theorem obstruction (n k : ℕ) (bad : n < k) (small : k ≤ 5)
    (simple : k ≤ n.choose 2) : n = 4 ∧ k = 5 := by
  have cases : n = 0 ∨ n = 1 ∨ n = 2 ∨ n = 3 ∨ n = 4 := by omega
  rcases cases with h|h|h|h|h
  · rw [h, show Nat.choose 0 2 = 0 by decide] at simple
    omega
  · rw [h, show Nat.choose 1 2 = 0 by decide] at simple
    omega
  · rw [h, show Nat.choose 2 2 = 1 by decide] at simple
    omega
  · rw [h, show Nat.choose 3 2 = 3 by decide] at simple
    omega
  · omega

/-- Edge indices may be any finite type. Isolated vertices are immaterial.
    Either give each edge its own endpoint, or obtain exactly one missing
    pair on four vertices. -/
theorem classify {E V : Type*} [Fintype E] [DecidableEq V]
    (ends : E → Finset V) (simple : Function.Injective ends)
    (two : ∀ e, (ends e).card = 2) (small : Fintype.card E ≤ 5) :
    (∃ f, Function.Injective f ∧ ∀ e, f e ∈ ends e) ∨
    (∃ s : Finset V, s.card = 4 ∧ ∃ p ∈ s.powersetCard 2,
      univ.image ends = s.powersetCard 2 \ {p}) := by
  classical
  by_cases hall : ∀ a : Finset E, a.card ≤ (a.biUnion ends).card
  · exact .inl ((all_card_le_biUnion_card_iff_existsInjective' ends).mp hall)
  right
  obtain ⟨a,fail⟩ := not_forall.mp hall
  let s := a.biUnion ends
  have sub : a.image ends ⊆ s.powersetCard 2 := by
    intro t ht
    obtain ⟨e,he,rfl⟩ := mem_image.mp ht
    exact mem_powersetCard.mpr ⟨fun _ hv => mem_biUnion.mpr ⟨e,he,hv⟩,two e⟩
  have within := card_le_card sub
  rw [card_image_of_injective a simple,card_powersetCard] at within
  have avail := card_le_univ a
  obtain ⟨four,five⟩ := obstruction s.card a.card (Nat.lt_of_not_ge fail)
    (avail.trans small) within
  have allEdges : a = univ := eq_univ_of_card a (by omega)
  have missing : (s.powersetCard 2 \ a.image ends).card = 1 := by
    rw [card_sdiff sub,card_powersetCard,card_image_of_injective a simple,four,five]
    decide
  obtain ⟨p,hp⟩ := card_eq_one.mp missing
  have mem : p ∈ s.powersetCard 2 \ a.image ends := by rw [hp]; exact mem_singleton_self _
  refine ⟨s,four,p,(mem_sdiff.mp mem).1,?_⟩
  rw [← allEdges, ← hp, sdiff_sdiff_eq_self sub]

#print axioms obstruction
#print axioms classify
end SixGraph
