import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Prod
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

/-!
A raw graph answer and its initial bit survive all changes outside a fixed set.
With one or three hidden slots, the existence of a *unique* correction on all
these fillings forces one on the empty filling. No promise on that filling.
-/

namespace MinorityBudget
open Finset
open scoped Classical
noncomputable section

variable {I J : Type}

theorem pair {s : Finset I} {p : ℕ} (r : I → Finset I)
    (small : ∀ i ∈ s, (r i).card ≤ p) (many : 2*p+1 < s.card) :
    ∃ i ∈ s, ∃ j ∈ s, i ≠ j ∧ j ∉ r i ∧ i ∉ r j := by
  by_contra! h
  let edges := s.biUnion fun i => (r i).image (fun j => (i,j))
  have cost : edges.card ≤ s.card*p := by
    apply card_biUnion_le.trans
    refine (sum_le_card_nsmul _ _ p ?_).trans (by simp)
    exact fun i hi => card_image_le.trans (small i hi)
  have arc (i j : I) (hi : i ∈ s) (hj : j ∈ r i) : (i,j) ∈ edges :=
    mem_biUnion.mpr ⟨i, hi, mem_image.mpr ⟨j, hj, rfl⟩⟩
  have cover : s ×ˢ s ⊆ (edges ∪ edges.image Prod.swap) ∪ s.image (fun i => (i,i)) := by
    rintro ⟨i,j⟩ hpair
    obtain ⟨hi,hj⟩ := mem_product.mp hpair
    apply mem_union.mpr
    by_cases same : i = j
    · exact Or.inr (mem_image.mpr ⟨i, hi, by rw [same]⟩)
    left
    apply mem_union.mpr
    by_cases hit : j ∈ r i
    · exact Or.inl (arc _ _ hi hit)
    exact Or.inr (mem_image.mpr ⟨(j,i), arc _ _ hj (h i hi j hj same hit), rfl⟩)
  have bound := (card_le_card cover).trans ((card_union_le _ _).trans (Nat.add_le_add
    ((card_union_le _ _).trans (Nat.add_le_add cost (card_image_le.trans cost)))
    card_image_le))
  rw [card_product] at bound
  have pos : 0 < s.card := by omega
  linarith [Nat.mul_lt_mul_of_pos_left many pos]

theorem fresh {s d : Finset I} (lt : d.card < s.card) : ∃ i ∈ s, i ∉ d := by
  by_contra! h
  exact Nat.not_le.mpr lt (card_le_card h)

theorem blank {s : Finset I} {p : ℕ} (many : 2*p+2 < s.card)
    (yes : Finset I → J → Prop) (seen : Finset I → J → Finset I)
    (small : ∀ a w, (seen a w).card ≤ p)
    (replay : ∀ a b w, yes a w → (∀ i ∈ seen a w, i ∈ a ↔ i ∈ b) → yes b w)
    (sync : ∀ a b w, yes a w → (∀ i ∈ seen a w, i ∈ a ↔ i ∈ b) → seen a w = seen b w)
    (legal : ∀ a ⊆ s, a.card = 1 ∨ a.card = 3 → ∃! w, yes a w) :
    ∃! w, yes ∅ w := by
  have unique (u v : J) (hu : yes ∅ u) (hv : yes ∅ v) : u = v := by
    have short := (card_union_le _ _).trans (Nat.add_le_add (small ∅ u) (small ∅ v))
    obtain ⟨i,hi,miss⟩ := fresh (s := s) (lt_of_le_of_lt short (by omega))
    apply (legal {i} (singleton_subset_iff.mpr hi) (Or.inl (card_singleton _))).unique
    · apply replay _ _ _ hu
      intro j hj
      have hji : j ≠ i := fun h => miss (mem_union_left _ (h ▸ hj))
      simp [hji]
    · apply replay _ _ _ hv
      intro j hj
      have hji : j ≠ i := fun h => miss (mem_union_right _ (h ▸ hj))
      simp [hji]
  suffices existsBlank : ∃ w, yes ∅ w by
    obtain ⟨u,hu⟩ := existsBlank
    exact ⟨u,hu,fun v hv => unique v u hv hu⟩
  by_contra h
  have pick (i : I) (hi : i ∈ s) : ∃ w, yes {i} w :=
    (legal {i} (singleton_subset_iff.mpr hi) (Or.inl (card_singleton _))).exists
  obtain ⟨i₀,hi₀⟩ := card_pos.mp (show 0 < s.card by omega)
  let w (i : I) := if hi : i ∈ s then (pick i hi).choose else (pick i₀ hi₀).choose
  have works (i : I) (hi : i ∈ s) : yes {i} (w i) := by
    simp only [w, dif_pos hi]
    exact (pick i hi).choose_spec
  let r (i : I) := seen {i} (w i)
  obtain ⟨i,hi,j,hj,d,ij,ji⟩ := pair r (fun _ _ => small _ _) (by omega : 2*p+1 < s.card)
  have diff : w i ≠ w j := by
    intro eq
    have same : r i = r j := by
      have si : r i = seen {i,j} (w i) := by
        apply sync _ _ _ (works i hi)
        intro a ha
        have aj : a ≠ j := fun e => ij (e ▸ ha)
        simp [aj]
      have sj : r j = seen {i,j} (w j) := by
        apply sync _ _ _ (works j hj)
        intro a ha
        have ai : a ≠ i := fun e => ji (e ▸ ha)
        simp [ai]
      rw [si, sj, eq]
    apply h
    refine ⟨w i, replay _ _ _ (works i hi) ?_⟩
    intro a ha
    have ai : a ≠ i := fun e => ji (same ▸ (show i ∈ r i from e ▸ ha))
    simp [ai]
  have short := (card_union_le _ _).trans (Nat.add_le_add
    ((card_union_le _ _).trans (Nat.add_le_add (small {i} (w i)) (small {j} (w j))))
    (show ({i,j} : Finset I).card ≤ 2 by simp [d]))
  obtain ⟨k,hk,miss⟩ := fresh (s := s) (lt_of_le_of_lt short (by omega))
  have ik : i ≠ k := by rintro rfl; simp at miss
  have jk : j ≠ k := by rintro rfl; simp at miss
  apply diff
  apply (legal {i,j,k} (insert_subset hi (insert_subset hj (singleton_subset_iff.mpr hk))) (Or.inr (by simp [d,ik,jk]))).unique
  · apply replay _ _ _ (works i hi)
    intro a ha
    have aj : a ≠ j := fun e => ij (e ▸ ha)
    have ak : a ≠ k := fun e => miss (mem_union_left _ (mem_union_left _ (e ▸ ha)))
    simp [aj, ak]
  · apply replay _ _ _ (works j hj)
    intro a ha
    have ai : a ≠ i := fun e => ji (e ▸ ha)
    have ak : a ≠ k := fun e => miss (mem_union_left _ (mem_union_right _ (e ▸ ha)))
    simp [ai, ak]

theorem price {m e q : ℕ} (large : 8*(e+1)*q ≤ m) (pos : 0 < m)
    (bound : (2*e+1+1)*m ≤ e*m + (2*e+1+1)*((2*e+1)*q)) : False := by
  linarith [Nat.mul_le_mul_left (e+1) large, Nat.zero_le (e*q), Nat.zero_le (e*e*q),
    Nat.zero_le q]

#print axioms pair
#print axioms blank
#print axioms price
end
end MinorityBudget
