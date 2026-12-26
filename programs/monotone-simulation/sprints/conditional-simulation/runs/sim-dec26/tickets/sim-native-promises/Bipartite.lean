import Incidence

namespace NativePlacement
variable {A E P : Type*} [Fintype A] [Nonempty A] [Fintype E]
variable (label : E → Finset A) (left right : E → P)

/-- If all data links are oriented from L to R, at least choose(v-|L|,2)
vertices of R are needed. This includes the case of a complete bipartite
eligible graph with isolated vertices. -/
theorem private_sites (L R : Finset P)
    (hl : ∀ e, left e ∈ L) (hr : ∀ e, right e ∈ R)
    (pairs : ∀ e, (label e).card = 2)
    (allPairs : ∀ s : Finset A, s.card = 2 → ∃ e, label e = s)
    (unique : Function.Injective label) (h : Covered label left right) :
    Nat.choose (Fintype.card A - L.card) 2 ≤ R.card := by
  classical
  have select (p : P) : ∃ a : A,
      (∃ b, Common label left right p b) → Common label left right p a := by
    by_cases hc : ∃ b, Common label left right p b
    · obtain ⟨b, hb⟩ := hc
      exact ⟨b, fun _ => hb⟩
    · exact ⟨Classical.arbitrary A, fun bad => (hc bad).elim⟩
  choose color hc using select
  let outside : Finset A := Finset.univ \ L.image color
  let rest := Finset.univ.filter (fun e => label e ⊆ outside)
  have large : Fintype.card A - L.card ≤ outside.card := by
    dsimp [outside]
    rw [Finset.card_sdiff (Finset.subset_univ _), Finset.card_univ]
    exact Nat.sub_le_sub_left Finset.card_image_le _
  have contained : outside.powersetCard 2 ⊆ rest.image label := by
    intro s hs
    obtain ⟨sub, size⟩ := Finset.mem_powersetCard.mp hs
    obtain ⟨e, he⟩ := allPairs s size
    exact Finset.mem_image.mpr ⟨e, Finset.mem_filter.mpr
      ⟨Finset.mem_univ _, by rw [he]; exact sub⟩, he⟩
  have privateRight : (rest : Set E).InjOn right := by
    intro e he f _ same
    apply unique
    apply Finset.eq_of_subset_of_card_le _ (by rw [pairs f, pairs e])
    intro a ha
    rcases h e a ha with hleft | hright
    · have hit := hc (left e) ⟨a, hleft⟩ e (Or.inl rfl)
      have hout := (Finset.mem_filter.mp he).2 hit
      exact ((Finset.mem_sdiff.mp hout).2 (Finset.mem_image_of_mem color (hl e))).elim
    · exact hright f (Or.inr same.symm)
  calc
    _ ≤ Nat.choose outside.card 2 := Nat.choose_le_choose 2 large
    _ = (outside.powersetCard 2).card := (Finset.card_powersetCard 2 outside).symm
    _ ≤ (rest.image label).card := Finset.card_le_card contained
    _ ≤ rest.card := Finset.card_image_le
    _ ≤ R.card := Finset.card_le_card_of_injOn right (fun e _ => hr e) privateRight

#print axioms private_sites
end NativePlacement
