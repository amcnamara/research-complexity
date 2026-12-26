import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Basic

namespace ComponentCap

open Finset
open scoped Classical

variable {V : Type*} [Fintype V] (beats : V → V → Prop)

noncomputable def mixed (S : Finset V) : Finset V :=
  univ.filter fun u => u ∉ S ∧ (∃ i ∈ S, beats i u) ∧ (∃ j ∈ S, ¬beats j u)

noncomputable def losses (S : Finset V) (i : V) : Finset V :=
  univ.filter fun u => u ∉ S ∧ ¬beats i u

/-- Transfer a low outside loss count from one overlapping set to another. -/
theorem overlap (S T : Finset V) (v i : V) (hv : v ∈ T) (hi : i ∈ T)
    (h : (mixed beats T).card ≤ 1) (hgap : (T \ S).card ≤ 2) :
    (losses beats S i).card ≤ (losses beats T v).card + 3 := by
  have sub : losses beats S i ⊆ (losses beats T v ∪ mixed beats T) ∪ (T \ S) := by
    intro x hx
    obtain ⟨ho, hix⟩ := (mem_filter.mp hx).2
    by_cases ht : x ∈ T
    · exact mem_union.mpr (.inr (mem_sdiff.mpr ⟨ht, ho⟩))
    apply mem_union_left
    by_cases hxv : beats v x
    · exact mem_union.mpr (.inr (mem_filter.mpr
        ⟨mem_univ _, ht, ⟨v, hv, hxv⟩, i, hi, hix⟩))
    · exact mem_union.mpr (.inl (mem_filter.mpr ⟨mem_univ _, ht, hxv⟩))
  have a := (card_le_card sub).trans (card_union_le _ _)
  have b := card_union_le (losses beats T v) (mixed beats T)
  omega

def gap (S R : Finset V) : Prop :=
  (∃ i ∈ S, ∀ x ∈ R, beats i x) ∧ (∃ j ∈ S, ∃ x ∈ R, ¬beats j x)

/-- Force one positive difference per color. The same blocker list works
for both colors. R contains the specified one of the two selected vertices. -/
theorem triggers (S : Finset V) (i : V) (hi : i ∈ S)
    (hm : 1 < (mixed beats S).card) :
    ∃ a ∈ mixed beats S, ∃ b ∈ mixed beats S, a ≠ b ∧
    ∃ B : Finset V, B.card ≤ (losses beats S i).card ∧
      a ∉ B ∧ b ∉ B ∧ B ⊆ univ \ S ∧
      ∀ R : Finset V, R ⊆ univ \ S → Disjoint B R →
        ∀ u ∈ ({a,b} : Finset V), u ∈ R → (∀ x ∈ R, x ∈ ({a,b} : Finset V) → x = u) →
          gap beats S R := by
  let H := (mixed beats S).filter (beats i)
  by_cases many : 1 < H.card
  · obtain ⟨a, ha, b, hb, hab⟩ := one_lt_card.mp many
    obtain ⟨ma, ia⟩ := mem_filter.mp ha
    obtain ⟨mb, ib⟩ := mem_filter.mp hb
    refine ⟨a, ma, b, mb, hab, losses beats S i, le_rfl, ?_, ?_, ?_, ?_⟩
    · exact fun h => (mem_filter.mp h).2.2 ia
    · exact fun h => (mem_filter.mp h).2.2 ib
    · exact fun x h => mem_sdiff.mpr ⟨mem_univ _, (mem_filter.mp h).2.1⟩
    intro R ho hd u hu hr _
    have mu : u ∈ mixed beats S := by
      simp only [mem_insert, mem_singleton] at hu
      rcases hu with rfl | rfl <;> assumption
    obtain ⟨j, hj, hjx⟩ := (mem_filter.mp mu).2.2.2
    refine ⟨⟨i, hi, ?_⟩, j, hj, u, hr, hjx⟩
    intro x hx
    by_contra bad
    exact disjoint_left.mp hd (mem_filter.mpr
      ⟨mem_univ _, (mem_sdiff.mp (ho hx)).2, bad⟩) hx
  obtain ⟨a, ma, chosen⟩ : ∃ a ∈ mixed beats S, ∀ x ∈ H, x = a := by
    by_cases h : H.Nonempty
    · obtain ⟨a, ha⟩ := h
      exact ⟨a, (mem_filter.mp ha).1, fun _ hx =>
        card_le_one_iff.mp (le_of_not_gt many) hx ha⟩
    obtain ⟨a, ha, _⟩ := one_lt_card.mp hm
    exact ⟨a, ha, fun x hx => False.elim (h ⟨x, hx⟩)⟩
  obtain ⟨b, mb, hba⟩ := exists_ne_of_one_lt_card hm a
  let B := losses beats S i \ {a,b}
  refine ⟨a, ma, b, mb, hba.symm, B, card_le_card sdiff_subset, ?_, ?_, ?_, ?_⟩
  · simp [B]
  · simp [B]
  · exact fun x h => mem_sdiff.mpr
      ⟨mem_univ _, (mem_filter.mp (mem_sdiff.mp h).1).2.1⟩
  intro R ho hd u hu hr only
  have mu : u ∈ mixed beats S := by
    simp only [mem_insert, mem_singleton] at hu
    rcases hu with rfl | rfl <;> assumption
  obtain ⟨_, ⟨w, hw, wu⟩, j, hj, ju⟩ := (mem_filter.mp mu).2
  refine ⟨⟨w, hw, ?_⟩, j, hj, u, hr, ju⟩
  intro x hx
  by_cases pair : x ∈ ({a,b} : Finset V)
  · rwa [only x hx pair]
  have out := (mem_sdiff.mp (ho hx)).2
  have ix : beats i x := by
    by_contra bad
    exact disjoint_left.mp hd (mem_sdiff.mpr
      ⟨mem_filter.mpr ⟨mem_univ _, out, bad⟩, pair⟩) hx
  by_contra wx
  have mx : x ∈ mixed beats S := mem_filter.mpr
    ⟨mem_univ _, out, ⟨i, hi, ix⟩, w, hw, wx⟩
  exact pair (mem_insert.mpr (.inl (chosen x (mem_filter.mpr ⟨mx, ix⟩))))

#print axioms overlap
#print axioms triggers
end ComponentCap
