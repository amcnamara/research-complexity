import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.Card
import Mathlib.Tactic.Ring

/- Summation and propagation in the folded observations.
   The work-tape and the code supplying the hypotheses are external. -/
namespace Folded
open Finset

/-- On a piece with constant old weight and matching sum the energy
    increment is exactly the sum of squared changes. -/
theorem increment {V : Type} (c : Finset V) (b : ℤ) (w : V → ℤ)
    (row : ∑ v ∈ c, w v = ∑ _v ∈ c, b) :
    ∑ v ∈ c, (w v - b)^2 = (∑ v ∈ c, (w v)^2) - ∑ _v ∈ c, b^2 := by
  calc
    _ = ∑ v ∈ c, (w v ^ 2 - b ^ 2 - (2*b)*(w v-b)) := by
      apply sum_congr rfl
      intro v _
      ring
    _ = _ := by
      rw [sum_sub_distrib, ← mul_sum, sum_sub_distrib, sum_sub_distrib, row,
        sub_self, mul_zero, sub_zero]

/-- One aggregate observation suffices for all pieces in a direction.
    Each piece is one column-slab group, argument and local coset.
    Flagged columns can be represented by singleton pieces. -/
theorem energy {I V : Type} (s : Finset I) (c : I → Finset V)
    (b : I → ℤ) (w : I → V → ℤ)
    (rows : ∀ i ∈ s, ∑ v ∈ c i, w i v = ∑ _v ∈ c i, b i)
    (total : (∑ i ∈ s, ∑ v ∈ c i, (w i v)^2) =
        ∑ i ∈ s, ∑ _v ∈ c i, (b i)^2) :
    ∀ i ∈ s, ∀ v ∈ c i, w i v = b i := by
  have zero : ∑ i ∈ s, ∑ v ∈ c i, (w i v - b i)^2 = 0 := by
    calc
      _ = ∑ i ∈ s, ((∑ v ∈ c i, (w i v)^2) - ∑ _v ∈ c i, (b i)^2) :=
          sum_congr rfl (fun i hi => increment _ _ _ (rows i hi))
      _ = 0 := by rw [sum_sub_distrib, total, sub_self]
  intro i hi v hv
  have each := (sum_eq_zero_iff_of_nonneg
    (fun _ _ => sum_nonneg (fun _ _ => sq_nonneg _))).mp zero i hi
  have one := (sum_eq_zero_iff_of_nonneg (fun _ _ => sq_nonneg _)).mp each v hv
  exact sub_eq_zero.mp (sq_eq_zero_iff.mp one)

/-- A changed symbol with preserved column sum has a distinct partner. -/
theorem partner {U : Type} (g : Finset U) (u : U) (mem : u ∈ g)
    (diff : U → ℤ) (changed : diff u ≠ 0) (bal : ∑ v ∈ g, diff v = 0) :
    ∃ v ∈ g, v ≠ u ∧ diff v ≠ 0 := by
  by_contra h
  have rest : ∀ v ∈ g, v ≠ u → diff v = 0 := by
    intro v hv ne
    by_contra hne
    exact h ⟨v, hv, ne, hne⟩
  exact changed ((sum_eq_single_of_mem u mem rest).symm.trans bal)

/-- Each direction supplies one new slab. If every affected slab costs
    strictly more than L edits then the total exceeds (p+1)L. -/
theorem distance {U J : Type} [Fintype J]
    (slabs : Finset U) (u : U) (G : J → Finset U)
    (hu : u ∈ slabs) (mem : ∀ j, u ∈ G j) (sub : ∀ j, G j ⊆ slabs)
    (disjoint : ∀ j k v, v ∈ G j → v ∈ G k → v ≠ u → j = k)
    (diff : U → ℤ) (changed : diff u ≠ 0) (bal : ∀ j, ∑ v ∈ G j, diff v = 0)
    (edits : U → ℕ) (L : ℕ) (code : ∀ v ∈ slabs, diff v ≠ 0 → L < edits v) :
    (Fintype.card J + 1) * L < ∑ v ∈ slabs, edits v := by
  classical
  choose pick hp using fun j => partner (G j) u (mem j) diff changed (bal j)
  have inj : Function.Injective pick := by
    intro j k h
    exact disjoint j k (pick j) (hp j).1 (by rw [h]; exact (hp k).1) (hp j).2.1
  let t := univ.image pick
  have outside : u ∉ t := by
    intro he
    obtain ⟨j, _, hj⟩ := mem_image.mp he
    exact (hp j).2.1 hj
  have size : (insert u t).card = Fintype.card J + 1 := by
    rw [card_insert_of_not_mem outside]
    unfold t
    rw [card_image_of_injective _ inj, card_univ]
  have subset : insert u t ⊆ slabs := by
    intro v hv
    rcases mem_insert.mp hv with rfl | ht
    · exact hu
    obtain ⟨j, _, rfl⟩ := mem_image.mp ht
    exact sub j (hp j).1
  have high : ∀ v ∈ insert u t, L < edits v := by
    intro v hv
    apply code v (subset hv)
    rcases mem_insert.mp hv with rfl | ht
    · exact changed
    obtain ⟨j, _, rfl⟩ := mem_image.mp ht
    exact (hp j).2.2
  calc
    _ = ∑ _v ∈ insert u t, L := by rw [sum_const, size, nsmul_eq_mul, Nat.cast_id]
    _ < ∑ v ∈ insert u t, edits v :=
      sum_lt_sum_of_nonempty (insert_nonempty _ _) high
    _ ≤ _ := sum_le_sum_of_subset_of_nonneg subset (fun _ _ _ => Nat.zero_le _)

#print axioms increment
#print axioms energy
#print axioms partner
#print axioms distance

end Folded
