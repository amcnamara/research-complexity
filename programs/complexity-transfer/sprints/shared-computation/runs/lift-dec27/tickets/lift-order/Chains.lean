import Cap

/-! Charge unsupported rows only once over a decreasing subsequence.
Rows deleted at other vertices are allowed to disappear in between. -/

namespace OrderCap
open Finset Localize

variable {I M : Type} [Fintype I] [Fintype M] [DecidableEq I] [DecidableEq M]
variable {X : Finset (Row I M)} {k t l : ℕ} {r b : ℚ}

omit [Fintype M] [DecidableEq I] in
/-- There is a containing side at the first deletion touching A.
The monotonicity hypothesis concerns the sides *before* their deletions. -/
lemma first_touch {n : ℕ} (U E : Fin n → Finset (Row I M))
    (nested : ∀ i j, i ≤ j → U j ⊆ U i) (within : ∀ i, E i ⊆ U i)
    {A : Finset (Row I M)} (ne : A.Nonempty) (sub : A ⊆ univ.biUnion E) :
    ∃ i, A ⊆ U i ∧ ∃ x ∈ A, x ∈ E i := by
  classical
  let hit := univ.filter fun i => ∃ x ∈ A, x ∈ E i
  have exists_hit : hit.Nonempty := by
    obtain ⟨x, hx⟩ := ne
    obtain ⟨i, hi, hxE⟩ := mem_biUnion.mp (sub hx)
    exact ⟨i, mem_filter.mpr ⟨hi, x, hx, hxE⟩⟩
  let i := hit.min' exists_hit
  have hi : i ∈ hit := min'_mem hit exists_hit
  refine ⟨i, ?_, (mem_filter.mp hi).2⟩
  intro x hx
  obtain ⟨j, hj, hxE⟩ := mem_biUnion.mp (sub hx)
  have hj' : j ∈ hit := mem_filter.mpr ⟨hj, x, hx, hxE⟩
  exact nested i j (min'_le hit j hj') (within j hxE)

/-- One row charge for a chain. E may be any subset of the unsupported rows. -/
theorem nested_charge (lim : Limited X k b)
    (cap : t + l ≤ k + 1) (hr : 0 ≤ r) (hm : r ≤ Fintype.card M)
    {δ : ℚ} (hd : 0 ≤ δ) (scale0 : r^t ≤ δ*(Fintype.card M : ℚ)^t) (hb : 0 ≤ b)
    {n : ℕ} (U E : Fin n → Finset (Row I M))
    (domain : ∀ i, U i ⊆ X) (nested : ∀ i j, i ≤ j → U j ⊆ U i)
    (within : ∀ i, E i ⊆ U i)
    (bad : ∀ i, ∀ x ∈ E i, ∀ A ⊆ U i, x ∈ A →
      ∀ J : Finset I, J.card < t → Fixed A J → ¬Fresh A J l r) :
    mass (univ.biUnion E) ≤ b * δ := by
  classical
  have sub : univ.biUnion E ⊆ X := by
    intro x hx
    obtain ⟨i, _, hxE⟩ := mem_biUnion.mp hx
    exact domain i (within i hxE)
  by_contra! large
  obtain ⟨A,J,ne,inc,small,fixed,fresh⟩ :=
    extract lim sub cap hr hm hd scale0 large hb
  obtain ⟨i, inside, x, hx, deleted⟩ := first_touch U E nested within ne inc
  exact bad i x deleted A inside hx J small fixed fresh

#print axioms OrderCap.nested_charge
end OrderCap
