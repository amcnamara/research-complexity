import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Card

/-!
A Boolean answer need only occur on some row for that one test.
Compatible triples of symbols intersect. A single hidden row agrees
with the chosen lists in at least a third of the positions.
-/
namespace ThreePrefixes

variable {Y J I : Type}

def separates (test : J → Y → Bool) : Prop :=
  ∀ a b : Fin 3 → Y, (∀ i j, a i ≠ b j) →
    ∃ t c, (∀ i, test t (a i) = c) ∧ (∀ j, test t (b j) ≠ c)

def legal (test : J → Y → Bool) (a : Fin 3 → Y) (out : J → Bool) : Prop :=
  ∀ t, ∃ i, test t (a i) = out t

theorem intersect {test : J → Y → Bool} (s : separates test)
    {a b : Fin 3 → Y} {out : J → Bool}
    (ha : legal test a out) (hb : legal test b out) :
    ∃ i j, a i = b j := by
  by_contra h
  obtain ⟨t, c, u, v⟩ := s a b (fun i j eq => h ⟨i, j, eq⟩)
  obtain ⟨i, hi⟩ := ha t
  obtain ⟨j, hj⟩ := hb t
  exact v j ((hj.trans hi.symm).trans (u i))

open Finset

theorem align [Fintype I] {test : J → Y → Bool} (s : separates test)
    (a b : I → Fin 3 → Y) (out : I → J → Bool)
    (ha : ∀ x, legal test (a x) (out x))
    (hb : ∀ x, legal test (b x) (out x)) :
    ∃ (i : Fin 3) (G : Finset I), Fintype.card I ≤ 3 * G.card ∧
      ∀ x ∈ G, ∃ j, a x i = b x j := by
  classical
  let hit (i : Fin 3) (x : I) := ∃ j, a x i = b x j
  let good (i : Fin 3) := univ.filter (hit i)
  have cover : univ ⊆ good 0 ∪ good 1 ∪ good 2 := by
    intro x hx
    obtain ⟨i, j, e⟩ := intersect s (ha x) (hb x)
    have h : x ∈ good i := mem_filter.mpr ⟨hx, j, e⟩
    have hi : i = 0 ∨ i = 1 ∨ i = 2 := by omega
    rcases hi with rfl | rfl | rfl <;> simp only [mem_union] <;> tauto
  have le := card_le_card cover
  rw [card_univ] at le
  have b1 := card_union_le (good 0) (good 1)
  have b2 := card_union_le (good 0 ∪ good 1) (good 2)
  have big : ∃ i, Fintype.card I ≤ 3 * (good i).card := by
    by_contra n
    have n0 : ¬ Fintype.card I ≤ 3 * (good 0).card := fun h => n ⟨0, h⟩
    have n1 : ¬ Fintype.card I ≤ 3 * (good 1).card := fun h => n ⟨1, h⟩
    have n2 : ¬ Fintype.card I ≤ 3 * (good 2).card := fun h => n ⟨2, h⟩
    omega
  obtain ⟨i, hi⟩ := big
  exact ⟨i, good i, hi, fun _ hx => (mem_filter.mp hx).2⟩

#print axioms intersect
#print axioms align
end ThreePrefixes
