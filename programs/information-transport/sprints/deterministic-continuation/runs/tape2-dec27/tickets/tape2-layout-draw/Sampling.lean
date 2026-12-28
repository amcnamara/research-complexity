import Mathlib.Data.Nat.Choose.Vandermonde
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Ring.Finset

namespace Draw
open Finset

variable {I A J : Type} [Fintype I] [Fintype A] [Fintype J]
  [DecidableEq I] [DecidableEq A]

/-- Draw one choice in each column. A test may have a different set of
    bad choices in each column. Count simultaneous hits at specified columns. -/
theorem selected (bad : I → Finset A) (s : Finset I) (b : ℕ)
    (bound : ∀ i, (bad i).card ≤ b) :
    #{f : I → A | ∀ i ∈ s, f i ∈ bad i}
      ≤ b ^ s.card * (Fintype.card A) ^ (Fintype.card I - s.card) := by
  classical
  let opts := fun i => if i ∈ s then bad i else (univ : Finset A)
  have eq : ({f : I → A | ∀ i ∈ s, f i ∈ bad i} : Finset (I → A)) = Fintype.piFinset opts := by
    ext f
    simp only [mem_filter, mem_univ, true_and, Fintype.mem_piFinset]
    exact forall_congr' (fun i => by by_cases h : i ∈ s <;> simp [opts, h])
  rw [eq, Fintype.card_piFinset, ← prod_mul_prod_compl s]
  apply Nat.mul_le_mul
  · rw [← prod_const]
    exact prod_le_prod (fun _ _ => Nat.zero_le _) fun i hi => by
      simpa [opts, hi] using bound i
  · rw [← card_compl, ← prod_const]
    exact prod_le_prod (fun _ _ => Nat.zero_le _) fun i hi => by
      simp [opts, mem_compl.mp hi]

/-- No independence between tests is assumed. -/
theorem hitList (bad : I → Finset A) (r b : ℕ) (bound : ∀ i, (bad i).card ≤ b) :
    #{f : I → A | r ≤ #{i | f i ∈ bad i}} ≤
      (Fintype.card I).choose r * (b ^ r * (Fintype.card A) ^ (Fintype.card I - r)) := by
  classical
  let sets := univ.powersetCard r (α := I)
  let allHit : Finset I → Finset (I → A) := fun s : Finset I => {f : I → A | ∀ i ∈ s, f i ∈ bad i}
  have cover : ({f : I → A | r ≤ #{i | f i ∈ bad i}} : Finset (I → A)) ⊆ sets.biUnion allHit := by
    intro f hf
    obtain ⟨s, sub, size⟩ := exists_subset_card_eq (mem_filter.mp hf).2
    exact mem_biUnion.mpr ⟨s, mem_powersetCard.mpr ⟨subset_univ _, size⟩,
      mem_filter.mpr ⟨mem_univ _, fun i hi => (mem_filter.mp (sub hi)).2⟩⟩
  refine (card_le_card cover).trans (card_biUnion_le.trans ?_)
  calc
    _ ≤ ∑ _ ∈ sets, b ^ r * (Fintype.card A) ^ (Fintype.card I - r) := by
      apply sum_le_sum
      intro s hs
      simpa only [allHit, (mem_powersetCard.mp hs).2] using selected bad s b bound
    _ = _ := by simp [sets, card_powersetCard]

theorem transversal (bad : J → I → Finset A) (r b : J → ℕ)
    (bound : ∀ j i, (bad j i).card ≤ b j)
    (room : (∑ j, (Fintype.card I).choose (r j) *
      (b j ^ r j * (Fintype.card A) ^ (Fintype.card I - r j))) <
        (Fintype.card A) ^ (Fintype.card I)) :
    ∃ f : I → A, ∀ j, #{i | f i ∈ bad j i} < r j := by
  classical
  let fail : J → Finset (I → A) := fun j => {f : I → A | r j ≤ #{i | f i ∈ bad j i}}
  by_contra! h
  have cover : (univ : Finset (I → A)) ⊆ univ.biUnion fail := by
    intro f _
    obtain ⟨j, hj⟩ := h f
    exact mem_biUnion.mpr ⟨j, mem_univ _, mem_filter.mpr ⟨mem_univ _, hj⟩⟩
  apply (Nat.not_le_of_lt room)
  rw [← Fintype.card_fun, ← card_univ]
  exact (card_le_card cover).trans (card_biUnion_le.trans
    (sum_le_sum fun j _ => hitList (bad j) (r j) (b j) (bound j)))

#print axioms selected
#print axioms hitList
#print axioms transversal
end Draw
