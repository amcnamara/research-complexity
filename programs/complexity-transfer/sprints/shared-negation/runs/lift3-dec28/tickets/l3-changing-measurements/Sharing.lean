import Mathlib

namespace SharedSources

variable {X A B W T : Type*}

/-- Exact common data under full support over the common observation.
    The joining argument does not require linear encoders. -/
theorem through_common (left : X → A) (right : X → B) (common : X → W)
    (l : A → T) (r : B → T) (agree : ∀ x, l (left x) = r (right x))
    (join : ∀ x y, common x = common y →
      ∃ z, left z = left x ∧ right z = right y)
    (x y : X) (same : common x = common y) : l (left x) = l (left y) := by
  obtain ⟨z, h, k⟩ := join x y same
  rw [← h, agree z, k, ← agree y]

/-- Conditional agreement of independent predictions is at most
    the probability of a most frequent first answer. -/
theorem modal [Fintype A] (p q : A → ℝ) (a : A)
    (upper : ∀ j, p j ≤ p a) (pos : ∀ j, 0 ≤ q j) (one : ∑ j, q j = 1) :
    ∑ j, p j * q j ≤ p a := by
  calc
    _ ≤ ∑ j, p a * q j := Finset.sum_le_sum fun j _ =>
      mul_le_mul_of_nonneg_right (upper j) (pos j)
    _ = p a := by rw [← Finset.mul_sum, one, mul_one]

/-- At the next charged record, the sum of all previously shared
    subspaces fits the public part of the current one. -/
theorem unused {K V ι : Type*} [Field K] [AddCommGroup V] [Module K V]
    (current : Subspace K V) (prior : ι → Subspace K V)
    (past : ι → Prop) (disjoint : ∀ i, past i → current ⊓ prior i = ⊥)
    (x : V) (new : x ∉ ⨆ (i : ι) (_ : ¬past i), prior i) :
    x ∉ ⨆ i, current ⊓ prior i := by
  classical
  have h : (⨆ i, current ⊓ prior i) ≤ ⨆ (i : ι) (_ : ¬past i), prior i := by
    apply iSup_le
    intro i
    by_cases old : past i
    · rw [disjoint i old]
      exact bot_le
    · exact inf_le_right.trans (le_iSup_of_le i (le_iSup_of_le old le_rfl))
  exact fun bad => new (h bad)

/-- Charge the same physical source once, at its first exposure in
    a chosen accounting order. -/
theorem pay {ι : Type*} [DecidableEq ι] {m : ℕ}
    (packets : Fin m → Finset ι) (sources : Finset ι)
    (inside : ∀ i, packets i ⊆ sources)
    (q : ℕ) (large : ∀ i, q ≤ (packets i).card)
    (fresh : ∀ i j, i < j → Disjoint (packets i) (packets j)) :
    m * q ≤ sources.card := by
  have disj : (↑(Finset.univ : Finset (Fin m)) : Set (Fin m)).PairwiseDisjoint packets := by
    intro i _ j _ ne
    rcases lt_or_gt_of_ne ne with h|h
    · exact fresh i j h
    · exact (fresh j i h).symm
  have subset : Finset.univ.biUnion packets ⊆ sources := by
    intro v hv
    obtain ⟨i, _, hi⟩ := Finset.mem_biUnion.mp hv
    exact inside i hi
  have h := Finset.card_le_card subset
  rw [Finset.card_biUnion disj] at h
  have s := Finset.sum_le_sum (s := Finset.univ) fun i _ => large i
  simpa using s.trans h

#print axioms through_common
#print axioms modal
#print axioms unused
#print axioms pay
end SharedSources
