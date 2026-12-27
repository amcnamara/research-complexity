import Mathlib.Combinatorics.Enumerative.DoubleCounting

/- The last counting step in packing.md, after building the cubes. -/
namespace DistinctFiber
open Finset

/-- Each cube has a unique exceptional point. If it is not falsely accepted,
the cube contains at least h false rejections. For a fixed list the varying
pair identifies its cube, limiting repetitions of the second kind of error. -/
theorem incidence {C X B : Type*} [DecidableEq X] [DecidableEq B]
    (cubes : Finset C) (pairs : Finset B) (fa fr : Finset X)
    (corner : C → X) (pair : C → B) (inside : C → X → Prop)
    [∀ i x, Decidable (inside i x)] (h : ℕ)
    (unique : Set.InjOn corner ↑cubes)
    (rangePair : ∀ i ∈ cubes, pair i ∈ pairs)
    (recover : ∀ x ∈ fr, ∀ i ∈ cubes, ∀ j ∈ cubes,
      inside i x → inside j x → pair i = pair j → i = j)
    (path : ∀ i ∈ cubes, corner i ∉ fa → h ≤ (fr.filter (inside i)).card) :
    cubes.card * h ≤ fa.card * h + fr.card * pairs.card := by
  let bad := cubes.filter fun i => corner i ∈ fa
  let good := cubes.filter fun i => corner i ∉ fa
  have hbad : bad.card ≤ fa.card := by
    have hinj : Set.InjOn corner ↑bad :=
      fun _ hi _ hj => unique (mem_filter.mp hi).1 (mem_filter.mp hj).1
    rw [← card_image_of_injOn hinj]
    apply card_le_card
    intro x hx
    obtain ⟨i, hi, rfl⟩ := mem_image.mp hx
    exact (mem_filter.mp hi).2
  have hgood : good.card * h ≤ fr.card * pairs.card := by
    apply card_mul_le_card_mul inside
    · intro i hi
      exact path i (mem_filter.mp hi).1 (mem_filter.mp hi).2
    · intro x hx
      let I := good.bipartiteBelow inside x
      have fact : ∀ i ∈ I, i ∈ cubes ∧ inside i x := by
        intro i hi
        obtain ⟨hi', hh⟩ := (mem_bipartiteBelow inside).mp hi
        exact ⟨(mem_filter.mp hi').1, hh⟩
      have hinj : Set.InjOn pair ↑I := by
        intro i hi j hj
        exact recover x hx i (fact i hi).1 j (fact j hj).1 (fact i hi).2 (fact j hj).2
      change I.card ≤ pairs.card
      rw [← card_image_of_injOn hinj]
      apply card_le_card
      intro b hb
      obtain ⟨i, hi, rfl⟩ := mem_image.mp hb
      exact rangePair i (fact i hi).1
  have hsplit : bad.card + good.card = cubes.card :=
    filter_card_add_filter_neg_card_eq_card (fun i => corner i ∈ fa)
  rw [← hsplit, Nat.add_mul]
  exact Nat.add_le_add (Nat.mul_le_mul_right h hbad) hgood

#print axioms incidence
end DistinctFiber
