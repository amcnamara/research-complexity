import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Set.Basic

namespace SummaryExchange

/-- Among starts on any fixed array, each isolated start needs its own state.
The array index may carry any common side information. -/
theorem isolated_bound {A S : Type} [Fintype A] [Fintype S] {c d : ℕ}
    (state : A → (Fin c → Fin d) → S)
    (bad : A → (Fin c → Fin d) → Prop)
    [Fintype {p : A × (Fin c → Fin d) // bad p.1 p.2}]
    (isolated : ∀ a x, bad a x → ∀ y, state a y = state a x → y = x) :
    Fintype.card {p : A × (Fin c → Fin d) // bad p.1 p.2} ≤
      Fintype.card A * Fintype.card S := by
  rw [← Fintype.card_prod]
  apply Fintype.card_le_of_injective
    (fun p => (p.val.1, state p.val.1 p.val.2))
  rintro ⟨⟨a, x⟩, hx⟩ ⟨⟨b, y⟩, _⟩ h
  change (a, state a x) = (b, state b y) at h
  obtain ⟨rfl, eq⟩ := Prod.mk.inj h
  exact Subtype.ext (Prod.ext rfl (isolated a x hx y eq.symm).symm)

theorem choices (c d : ℕ) :
    Fintype.card (Fin c → Fin d) = d ^ c := by
  rw [Fintype.card_fun, Fintype.card_fin, Fintype.card_fin]

variable {I D U : Type} (row : I → D → U)

def picked (x : I → D) : Set U := {z | ∃ i, row i (x i) = z}

/-- The new word uses the unchanged exterior of the old selection.
Each original selected position is necessary throughout the pool. -/
theorem exchange {S : Type} (x y : I → D) (X P Q : Set U)
    (win : Set U → Prop) (state : Set U → S)
    (hrow : ∀ i b j e, row i b = row j e → i = j ∧ b = e)
    (inside : picked row x ⊆ X) (sub : X ⊆ P)
    (live : ∀ i b, row i b ∈ P ∧ row i b ∉ Q)
    (new_pos : ∀ i b, b ≠ x i → row i b ∉ X)
    (necessary : ∀ Z, Z ⊆ P → win Z → picked row x ⊆ Z)
    (extend : ∀ E A B : Set U, Disjoint E A → Disjoint E B → state A = state B →
      state (E ∪ A) = state (E ∪ B))
    (same : state (picked row x) = state (picked row y)) (ne : y ≠ x) :
    let Y := (X \ picked row x) ∪ picked row y
    ¬win Y ∧ state X = state Y ∧ (∀ z ∈ Q, z ∈ X ↔ z ∈ Y) ∧
      X \ Y ⊆ picked row x := by
  let E := X \ picked row x
  let Y := E ∪ picked row y
  have old : E ∪ picked row x = X := Set.diff_union_of_subset inside
  have part : Disjoint E (picked row x) := Set.disjoint_left.mpr
    (fun _ hz h => hz.2 h)
  have yp : Y ⊆ P := by
    rintro z (hz | ⟨i, rfl⟩)
    · exact sub hz.1
    · exact (live i (y i)).1
  have lost : ¬win Y := by
    intro good
    apply ne
    funext i
    have mem : row i (x i) ∈ picked row x := ⟨i, rfl⟩
    rcases necessary Y yp good mem with h | ⟨j, h⟩
    · exact (h.2 mem).elim
    · obtain ⟨rfl, eq⟩ := hrow j (y j) i (x i) h
      exact eq
  have out : ∀ z ∈ Q, ∀ a, z ∉ picked row a := by
    rintro z hz a ⟨i, rfl⟩
    exact (live i (a i)).2 hz
  refine ⟨lost, ?_, ?_, ?_⟩
  · have fresh : Disjoint E (picked row y) := by
      apply Set.disjoint_left.mpr
      rintro z hz ⟨i, rfl⟩
      by_cases h : y i = x i
      · exact hz.2 ⟨i, by rw [h]⟩
      · exact new_pos i (y i) h hz.1
    have eq := extend E _ _ part fresh same
    rw [old] at eq
    exact eq
  · intro z hz
    exact ⟨fun hx => Or.inl ⟨hx, out z hz x⟩,
      fun hy => hy.elim (fun a => a.1) (fun b => (out z hz y b).elim)⟩
  · intro z hz
    by_contra hn
    exact hz.2 (Or.inl ⟨hz.1, hn⟩)

#print axioms isolated_bound
#print axioms choices
#print axioms exchange

end SummaryExchange
