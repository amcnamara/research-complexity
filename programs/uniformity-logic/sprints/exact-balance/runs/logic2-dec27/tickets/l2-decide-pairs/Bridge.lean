import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Union
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SimultaneousPairs
open Finset

def crowd (S : Finset ℕ) (f : ℕ → ℕ) :=
  S.filter (fun i => 1 < (S.filter (fun j => f j = f i)).card)

-- Count twice the deficit, separately in each nonempty bucket.
theorem load (S : Finset ℕ) (f : ℕ → ℕ) :
    (crowd S f).card + 2*(S.image f).card ≤ 2*S.card := by
  let fiber := fun (T : Finset ℕ) b => T.filter fun j => f j = b
  have split (T : Finset ℕ) (sub : T ⊆ S) :
      ∑ b ∈ S.image f, (fiber T b).card = T.card := by
    unfold fiber
    rw [sum_card_fiberwise_eq_card_filter,
      filter_true_of_mem (fun i hi => mem_image_of_mem f (sub hi))]
  have sub : crowd S f ⊆ S := filter_subset _ _
  have two : 2*(S.image f).card = ∑ _b ∈ S.image f, 2 := by
    rw [sum_const_nat (fun _ _ => rfl), Nat.mul_comm]
  rw [← split (crowd S f) sub, two, ← sum_add_distrib, ← split S Subset.rfl, mul_sum]
  refine sum_le_sum (fun b hb => ?_)
  obtain ⟨j,hj,rfl⟩ := mem_image.mp hb
  have pos : 0 < (fiber S (f j)).card := card_pos.mpr ⟨j,mem_filter.mpr ⟨hj,rfl⟩⟩
  have small : (fiber (crowd S f) (f j)).card ≤ (fiber S (f j)).card :=
    card_le_card fun _ hx => mem_filter.mpr ⟨sub (mem_filter.mp hx).1,(mem_filter.mp hx).2⟩
  by_cases ne : (fiber (crowd S f) (f j)).Nonempty
  · obtain ⟨i,hi⟩ := ne
    obtain ⟨hc,he⟩ := mem_filter.mp hi
    have count : 1 < (fiber S (f i)).card := (mem_filter.mp hc).2
    rw [he] at count
    omega
  · rw [not_nonempty_iff_eq_empty.mp ne, card_empty]
    omega

-- G indexes the maps. This needs a bound on the sum of image sizes
-- and does not require an upper bound for the worst individual load.
theorem total (S G : Finset ℕ) (f : ℕ → ℕ → ℕ) (D : ℕ)
    (expand : S.card*(G.card-D) ≤ ∑ g ∈ G, (S.image (f g)).card) :
    ∑ g ∈ G, (crowd S (f g)).card ≤ 2*S.card*D := by
  have s : ∑ g ∈ G, (crowd S (f g)).card + 2*(∑ g ∈ G, (S.image (f g)).card)
      ≤ G.card*(2*S.card) := by
    rw [mul_sum, ← sum_add_distrib]
    calc
      _ ≤ ∑ _g ∈ G, 2*S.card := sum_le_sum (fun g _ => load S (f g))
      _ = _ := sum_const_nat (fun _ _ => rfl)
  have add := Nat.mul_le_mul_left S.card (show G.card ≤ G.card-D+D by omega)
  linarith

-- Label errors are charged once on each word. The test R may use a
-- different positive formula for each word (for instance its map field).
def errors (Ω : Finset ℕ) (S : Finset ℕ) (X : ℕ → Finset ℕ) (i : ℕ) :=
  Ω.filter (fun w => ¬ (i ∈ X w ↔ i ∈ S))

theorem simultaneous (Ω I S : Finset ℕ) (X : ℕ → Finset ℕ)
    (base : S ⊆ I) (step : ∀ w ∈ Ω, X w ⊆ I)
    (per : ∀ i ∈ I, 12 * I.card * (errors Ω S X i).card ≤ Ω.card)
    (nonempty : 0 < I.card) :
    ∃ B ⊆ Ω, 12*B.card ≤ Ω.card ∧ ∀ w ∈ Ω, w ∉ B → X w = S := by
  let B := I.biUnion (errors Ω S X)
  have bill : 12*I.card*B.card ≤ I.card*Ω.card := by
    calc
      _ ≤ 12*I.card*(∑ i ∈ I, (errors Ω S X i).card) :=
        Nat.mul_le_mul_left _ card_biUnion_le
      _ = ∑ i ∈ I, 12*I.card*(errors Ω S X i).card := mul_sum _ _ _
      _ ≤ ∑ _i ∈ I, Ω.card := sum_le_sum per
      _ = _ := sum_const_nat (fun _ _ => rfl)
  have count : 12*B.card ≤ Ω.card := by
    apply Nat.le_of_mul_le_mul_left _ nonempty
    linarith
  refine ⟨B,biUnion_subset.mpr (fun _ _ => filter_subset _ _),count,?_⟩
  intro w hw clean
  ext i
  by_cases hi : i ∈ I
  · by_contra fail
    exact clean (mem_biUnion.mpr ⟨i,hi,mem_filter.mpr ⟨hw,fail⟩⟩)
  · exact iff_of_false (fun hx => hi (step w hw hx)) (fun hs => hi (base hs))

theorem population (Ω B S : Finset ℕ) (X : ℕ → Finset ℕ)
    (R : ℕ → Finset ℕ → Bool) (good : ∀ w ∈ Ω, w ∉ B → X w = S) :
    let observed := Ω.filter (fun w => R w (X w))
    let ideal := Ω.filter (fun w => R w S)
    observed.card ≤ ideal.card + B.card ∧ ideal.card ≤ observed.card + B.card := by
  intro observed ideal
  have left : observed ⊆ ideal ∪ B := by
    intro w h
    by_cases bad : w ∈ B
    · exact mem_union_right _ bad
    obtain ⟨hw,yes⟩ := mem_filter.mp h
    rw [good w hw bad] at yes
    exact mem_union_left _ (mem_filter.mpr ⟨hw,yes⟩)
  have right : ideal ⊆ observed ∪ B := by
    intro w h
    by_cases bad : w ∈ B
    · exact mem_union_right _ bad
    obtain ⟨hw,yes⟩ := mem_filter.mp h
    exact mem_union_left _ (mem_filter.mpr ⟨hw,by rw [good w hw bad]; exact yes⟩)
  exact ⟨(card_le_card left).trans (card_union_le _ _),
    (card_le_card right).trans (card_union_le _ _)⟩

-- Every member that was never isolated is retained. Spurious residual
-- memberships among already isolated true members need no correction.
theorem recover (S G Z : Finset ℕ) (Y : ℕ → Finset ℕ)
    (includeAll : ∀ i ∈ S, (∀ g ∈ G, i ∈ Y g) → i ∈ Z)
    (low : ∀ i, i ∉ S → i ∉ Z) :
    (G.biUnion (fun g => S \ Y g)) ∪ Z = S := by
  ext i
  constructor
  · intro h
    rcases mem_union.mp h with someMap | retained
    · obtain ⟨g,_,hi⟩ := mem_biUnion.mp someMap
      exact (mem_sdiff.mp hi).1
    by_contra out
    exact low i out retained
  · intro h
    by_cases hidden : ∀ g ∈ G, i ∈ Y g
    · exact mem_union_right _ (includeAll i h hidden)
    push_neg at hidden
    obtain ⟨g,hg,miss⟩ := hidden
    exact mem_union_left _ (mem_biUnion.mpr ⟨g,hg,mem_sdiff.mpr ⟨h,miss⟩⟩)

#print axioms load
#print axioms total
#print axioms simultaneous
#print axioms population
#print axioms recover
end SimultaneousPairs
