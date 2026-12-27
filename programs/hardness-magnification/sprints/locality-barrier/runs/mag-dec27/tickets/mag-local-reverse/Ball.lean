import Mathlib.Data.Finset.Max
import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Powerset
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Finset.Card

/-! A polynomial is represented by its family of squarefree monomials
with coefficient one. A point is represented by the set of its ones. -/
namespace Reverse.Ball
open Finset
variable {I J : Type} [DecidableEq I] [DecidableEq J]

def ev (A : Finset (Finset I)) (x : Finset I) : Bool :=
  ((A.filter fun u => u ⊆ x).card % 2 == 1)

private theorem at_one (A B : Finset (Finset I)) (x : Finset I)
    (hx : x ∈ A) (out : x ∉ B)
    (smaller : ∀ u : Finset I, u ⊂ x → (u ∈ A ↔ u ∈ B)) :
    ev A x ≠ ev B x := by
  have sets : A.filter (fun u => u ⊆ x) = insert x (B.filter fun u => u ⊆ x) := by
    ext u
    by_cases eq : u = x
    · subst u
      simp [hx]
    · rw [mem_filter, mem_insert, mem_filter, or_iff_right eq]
      constructor
      · rintro ⟨hu, sub⟩
        exact ⟨(smaller u (Finset.ssubset_iff_subset_ne.mpr ⟨sub, eq⟩)).mp hu, sub⟩
      · rintro ⟨hu, sub⟩
        exact ⟨(smaller u (Finset.ssubset_iff_subset_ne.mpr ⟨sub, eq⟩)).mpr hu, sub⟩
  have miss : x ∉ B.filter (fun u => u ⊆ x) := fun h => out (mem_filter.mp h).1
  unfold ev
  rw [sets, card_insert_of_not_mem miss]
  intro eq
  have iff : ((B.filter fun u => u ⊆ x).card + 1) % 2 = 1 ↔
      (B.filter fun u => u ⊆ x).card % 2 = 1 := by
    simp only [← beq_iff_eq (α := ℕ)]
    rw [eq]
  omega

/-- Two different polynomials disagree at a point indexed by a monomial
in at least one of them. In particular low degree is detected on a ball. -/
theorem witness {A B : Finset (Finset I)} (ne : A ≠ B) :
    ∃ x : Finset I, (x ∈ A ∨ x ∈ B) ∧ ev A x ≠ ev B x := by
  let D := (A \ B) ∪ (B \ A)
  have live : D.Nonempty := by
    by_contra none
    apply ne
    ext u
    exact ⟨fun ha => Classical.byContradiction fun hb =>
      none ⟨u, mem_union_left _ (mem_sdiff.mpr ⟨ha,hb⟩)⟩, fun hb => Classical.byContradiction fun ha =>
      none ⟨u, mem_union_right _ (mem_sdiff.mpr ⟨hb,ha⟩)⟩⟩
  obtain ⟨x, hx, low⟩ := exists_min_image D Finset.card live
  have agree (u : Finset I) (proper : u ⊂ x) : u ∈ A ↔ u ∈ B := by
    have no : u ∉ D := fun h => (not_le.mpr (card_lt_card proper)) (low u h)
    simp only [D, mem_union, mem_sdiff] at no
    tauto
  rcases mem_union.mp hx with h|h
  · obtain ⟨a,b⟩ := mem_sdiff.mp h
    exact ⟨x, Or.inl a, at_one _ _ x a b agree⟩
  · obtain ⟨b,a⟩ := mem_sdiff.mp h
    exact ⟨x, Or.inr b, Ne.symm (at_one _ _ x b a fun u h => (agree u h).symm)⟩

/-- A shattered projection F whose small monomials pull back into the
degree radius of the collision ball has many distinct collision images. -/
theorem collision_bound (F : Finset I → Finset J) (onto : Function.Surjective F)
    (Y : Finset (Finset J)) (radius : ℕ) (small : ∀ x : Finset I, x.card < radius → F x ∈ Y)
    (terms : Finset (Finset J))
    (pull : ∀ A ⊆ terms, ∃ P : Finset (Finset I),
      (∀ x ∈ P, x.card < radius) ∧ ∀ x, ev P x = ev A (F x)) :
    terms.card ≤ Y.card := by
  classical
  let code : ↥terms.powerset → (↥Y → Bool) := fun A y => ev A.val y.val
  have inj : Function.Injective code := by
    rintro ⟨A, hA⟩ ⟨B, hB⟩ same
    obtain ⟨P, loP, p⟩ := pull A (mem_powerset.mp hA)
    obtain ⟨Q, loQ, q⟩ := pull B (mem_powerset.mp hB)
    have pq : P = Q := by
      by_contra ne
      obtain ⟨x, hx, diff⟩ := witness ne
      have mem := small x (hx.elim (loP x) (loQ x))
      apply diff
      rw [p, q]
      exact congrFun same ⟨F x, mem⟩
    apply Subtype.ext
    change A = B
    by_contra ne
    obtain ⟨y, _, diff⟩ := witness ne
    obtain ⟨x,rfl⟩ := onto y
    apply diff
    rw [← p, ← q, pq]
  have n := Fintype.card_le_of_injective code inj
  simp only [Fintype.card_coe, card_powerset, Fintype.card_fun, Fintype.card_bool] at n
  exact (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mp n

end Reverse.Ball
#print axioms Reverse.Ball.witness
#print axioms Reverse.Ball.collision_bound
