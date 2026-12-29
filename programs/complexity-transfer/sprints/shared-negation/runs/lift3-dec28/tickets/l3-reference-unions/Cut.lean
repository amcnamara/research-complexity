import Mathlib.Data.Finset.Card

/-! Splicing certificates with named shared literals. V denotes sites, A their
local alphabet, I an arbitrary bucket of accepting proofs, P a data port. -/
namespace SharedCut
open Classical

variable {I V A P : Type}

/-- Negative obligations can be arbitrary if enough legal spare ports remain.
A completion avoids the missing site and the union of forbidden ports. -/
theorem complete {pos free : Finset P} {m : ℕ}
    (h : pos ⊆ free) (small : pos.card ≤ m) (room : m ≤ free.card) :
    ∃ t, pos ⊆ t ∧ t ⊆ free ∧ t.card = m :=
  Finset.exists_subsuperset_card_eq h small room

theorem crossSize {a a' b' : Finset P} {m : ℕ} (fixedSize : a.card = a'.card)
    (common : a' ∩ b' ⊆ a ∩ b') (bound : (a' ∪ b').card ≤ m) :
    (a ∪ b').card ≤ m := by
  have ha := Finset.card_union_add_card_inter a b'
  have hb := Finset.card_union_add_card_inter a' b'
  have hc := Finset.card_le_card common
  omega

variable (L R : I → Finset V) (D : Finset V)

/-- Mixed certificates covering every site force a common partition. -/
theorem sameSide
    (shared : ∀ i, L i ∩ R i = D)
    (covers : ∀ i j, ∀ v, v ∈ L i ∪ R j) (i j : I) :
    L i = L j := by
  have sub : ∀ x y, L x ⊆ L y := by
    intro x y v hx
    rcases Finset.mem_union.mp (covers y x v) with p | p
    · exact p
    · have h : v ∈ L y ∩ R y := by
        rw [shared y, ← shared x]
        exact Finset.mem_inter.mpr ⟨hx, p⟩
      exact (Finset.mem_inter.mp h).1
  exact Finset.Subset.antisymm (sub i j) (sub j i)

/-- When the crossing of two certificates has a legal completion, any edge
it separates must have a common label on the entire bucket. -/
theorem fixedBit (f : I → V → A) (ok : (V → A) → Prop)
    (hybrid : ∀ i j, ∃ z, ok z ∧ (∀ u ∈ L i, z u = f i u) ∧
      ∀ v ∈ R j, z v = f j v)
    (rows : ∀ i, ok (f i)) {u v : V} (a b : A → Bool)
    (edge : ∀ z, ok z → a (z u) = b (z v))
    (i j : I) (hu : u ∈ L i) (hv : v ∈ R j) :
    a (f i u) = a (f j u) := by
  obtain ⟨z, hz, x, y⟩ := hybrid i j
  rw [edge _ (rows j), ← x _ hu, ← y _ hv, edge _ hz]

#print axioms complete
#print axioms crossSize
#print axioms sameSide
#print axioms fixedBit
end SharedCut
