import Mathlib.Data.Fintype.Pi
import Mathlib.Combinatorics.Pigeonhole
import Mathlib.Algebra.BigOperators.Ring.Finset

/- C is the set of descriptions consistent with the conditioning prefix.
   The extended word at the requested length is read separately on each
   description. Multiplicities of the same word need not be one. -/
namespace PrefixCode
variable {A B : Type} [DecidableEq B] (C : Finset A) (word : A → B) (b : ℕ)

def fibre (v : B) := C.filter (fun x => word x = v)

def large : Finset B :=
  (C.image word).filter fun v => C.card < 2^b * (fibre C word v).card

theorem packing : (large C word b).card < 2^b := by
  classical
  let L := large C word b
  by_cases ne : L.Nonempty
  · have hc : 0 < C.card := by
      obtain ⟨v,h⟩ := ne
      obtain ⟨x,hx,_⟩ := Finset.mem_image.mp (Finset.mem_filter.mp h).1
      exact Finset.card_pos.mpr ⟨x,hx⟩
    have hd : (↑L : Set B).PairwiseDisjoint (fibre C word) := by
      intro v _ w _ h
      apply Finset.disjoint_left.mpr
      intro x hv hw
      exact h ((Finset.mem_filter.mp hv).2.symm.trans (Finset.mem_filter.mp hw).2)
    have sub : L.biUnion (fibre C word) ⊆ C := by
      intro x hx
      obtain ⟨v, _, hv⟩ := Finset.mem_biUnion.mp hx
      exact (Finset.mem_filter.mp hv).1
    have aux : L.card * C.card < 2^b * C.card := by
      calc
        L.card * C.card = ∑ _v ∈ L, C.card := by simp
        _ < ∑ v ∈ L, 2^b * (fibre C word v).card :=
          Finset.sum_lt_sum_of_nonempty ne fun v hv => (Finset.mem_filter.mp hv).2
        _ = 2^b * (L.biUnion (fibre C word)).card := by
          rw [Finset.card_biUnion hd, Finset.mul_sum]
        _ ≤ 2^b * C.card := Nat.mul_le_mul_left _ (Finset.card_le_card sub)
    exact (Nat.mul_lt_mul_right hc).mp aux
  · change L.card < 2^b
    rw [Finset.not_nonempty_iff_eq_empty.mp ne, Finset.card_empty]
    exact Nat.pow_pos (by decide)

/-- One public decoder works for all qualifying descriptions in this
    class. It can signal failure on unused codes, even for an empty class. -/
theorem decoder :
    ∃ read : Fin (2^b) → Option B,
      (∀ v, (∃ i, read i = some v) ↔ v ∈ large C word b) ∧
      ∀ x ∈ C, C.card < 2^b * (fibre C word (word x)).card →
        ∃ i, read i = some (word x) := by
  classical
  let L := large C word b
  have size : Fintype.card (↥L) ≤ Fintype.card (Fin (2^b)) := by
    rw [Fintype.card_coe, Fintype.card_fin]
    exact Nat.le_of_lt (packing C word b)
  obtain ⟨f⟩ := Function.Embedding.nonempty_of_card_le size
  let read (i : Fin (2^b)) : Option B :=
    if h : ∃ v : ↥L, f v = i then some h.choose.val else none
  have range : ∀ v, (∃ i, read i = some v) ↔ v ∈ L := by
    intro v
    constructor
    · rintro ⟨i,hi⟩
      unfold read at hi
      split at hi
      · rename_i h
        exact (Option.some.inj hi) ▸ h.choose.property
      · contradiction
    · intro hv
      let w : ↥L := ⟨v,hv⟩
      refine ⟨f w, ?_⟩
      have h : ∃ z : ↥L, f z = f w := ⟨w,rfl⟩
      unfold read
      rw [dif_pos h, f.injective h.choose_spec]
  refine ⟨read, range, fun x hx h => (range _).mpr ?_⟩
  exact Finset.mem_filter.mpr ⟨Finset.mem_image.mpr ⟨x,hx,rfl⟩,h⟩

/-- The count at each selected drop shrinks from the last selected
    count. No bound on overshoot or on lengths between drops is needed. -/
theorem drops {a k : ℕ} (pos : 0 < b) (count : ℕ → ℕ)
    (cap : count 0 ≤ 2^a) (last : 0 < count k)
    (step : ∀ i < k, 2^b * count (i+1) ≤ count i) : k ≤ a / b := by
  have aux (i : ℕ) (hi : i ≤ k) : (2^b)^i * count i ≤ 2^a := by
    induction i with
    | zero => simpa using cap
    | succ i ih =>
      rw [pow_succ, Nat.mul_assoc]
      exact (Nat.mul_le_mul_left _ (step i hi)).trans (ih (by omega))
  have h : 2^(k*b) ≤ 2^a := by
    rw [Nat.mul_comm k b, pow_mul]
    exact (Nat.le_mul_of_pos_right _ last).trans (aux k le_rfl)
  apply (Nat.le_div_iff_mul_le pos).mpr
  by_contra! bad
  exact (Nat.not_lt.mpr h) (Nat.pow_lt_pow_right (by decide : 1 < 2) bad)

#print axioms packing
#print axioms decoder
#print axioms drops
end PrefixCode
