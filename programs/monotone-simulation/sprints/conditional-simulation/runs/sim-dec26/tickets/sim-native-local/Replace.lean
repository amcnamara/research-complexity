import Mathlib.Data.Fintype.Powerset

/-! At linear arity a clique certificate may replace an old vertex. -/
namespace NativeReplacement
open Finset
variable {V : Type*} {R : V → V → Prop} {i j t : V}

def Clique (R : V → V → Prop) (S : Finset V) : Prop :=
  ∀ a ∈ S, ∀ b ∈ S, a ≠ b → R a b

def Test (R : V → V → Prop) (i j t : V) (S : Finset V) : Prop :=
  (∀ a ∈ S, ∀ b ∈ S, a ≠ b → ¬(a = i ∧ b = j) → ¬(a = j ∧ b = i) → R a b) ∧
  (i ∈ S → j ∈ S →
    (t ∈ S → R i j ∧ R t i) ∧
    (t ∉ S → R i j ∨ ∀ u, u ≠ t → u ≠ i → R t u))

theorem test_iff [DecidableEq V] (sym : ∀ a b, R a b → R b a)
    (ij : i ≠ j) (ti : t ≠ i) (k : ℕ) :
    (∃ S : Finset V, S.card = k ∧ Test R i j t S) ↔
      ∃ S : Finset V, S.card = k ∧ Clique R S := by
  constructor
  · rintro ⟨S, count, rest, guard⟩
    by_cases haveEdge : i ∈ S → j ∈ S → R i j
    · refine ⟨S, count, ?_⟩
      intro a ha b hb ne
      by_cases fwd : a = i ∧ b = j
      · obtain ⟨rfl, rfl⟩ := fwd
        exact haveEdge ha hb
      by_cases rev : a = j ∧ b = i
      · obtain ⟨rfl, rfl⟩ := rev
        exact sym _ _ (haveEdge hb ha)
      exact rest a ha b hb ne fwd rev
    have hi : i ∈ S := by
      by_contra no
      exact haveEdge (fun h => (no h).elim)
    have hj : j ∈ S := by
      by_contra no
      exact haveEdge (fun _ h => (no h).elim)
    have absent : ¬ R i j := fun h => haveEdge (fun _ _ => h)
    have ht : t ∉ S := fun h => absent ((guard hi hj).1 h).1
    have star := ((guard hi hj).2 ht).resolve_left absent
    refine ⟨insert t (S.erase i), ?_, ?_⟩
    · have fresh : t ∉ S.erase i := fun h => ht (mem_erase.mp h).2
      rw [card_insert_of_not_mem fresh, card_erase_add_one hi, count]
    intro a ha b hb ne
    rcases mem_insert.mp ha with rfl | ha'
    · exact star b (Ne.symm ne)
        (mem_erase.mp ((mem_insert.mp hb).resolve_left (Ne.symm ne))).1
    rcases mem_insert.mp hb with rfl | hb'
    · exact sym _ _ (star a ne (mem_erase.mp ha').1)
    obtain ⟨ai, ina⟩ := mem_erase.mp ha'
    obtain ⟨bi, inb⟩ := mem_erase.mp hb'
    exact rest a ina b inb ne (fun h => ai h.1) (fun h => bi h.2)
  · rintro ⟨S, count, clique⟩
    refine ⟨S, count, fun a ha b hb ne _ _ => clique a ha b hb ne, ?_⟩
    intro hi hj
    have edge := clique i hi j hj ij
    exact ⟨fun ht => ⟨edge, clique t ht i hi ti⟩, fun _ => Or.inl edge⟩

#print axioms test_iff
end NativeReplacement
