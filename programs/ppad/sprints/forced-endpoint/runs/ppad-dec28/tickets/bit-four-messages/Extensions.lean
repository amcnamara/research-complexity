import Mathlib.Data.Fintype.Pi
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.EquivFin
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Logic.Equiv.Basic

/- The first-message class is arbitrary. Equal histograms give extensions.
   Among prefix-compatible permutations every attainable target for the
   next block has the same multiplicity. Count all incidences before
   discarding permutations supporting too few children. -/
namespace Extensions
open Finset

variable {I A B : Type} [Fintype I]

theorem realize [DecidableEq B] (x y : I → B)
    (hist : ∀ z, Fintype.card {i // y i = z} = Fintype.card {i // x i = z}) :
    ∃ p : Equiv.Perm I, ∀ i, x (p i) = y i := by
  let e := fun z => Fintype.equivOfCardEq (hist z)
  exact ⟨Equiv.ofFiberEquiv e, Equiv.ofFiberEquiv_map e⟩

variable [DecidableEq I] [Fintype B] [DecidableEq B]

theorem extend (P : Finset (Equiv.Perm I)) (a b : I → A)
    (spec : ∀ p : Equiv.Perm I, p ∈ P ↔ ∀ i, a (p i) = b i)
    (x y : I → B) (yes : ∃ t ∈ P, ∀ i, x (t i) = y i) :
    P.card ≤ Fintype.card (I → B) * (P.filter fun p => ∀ i, x (p i) = y i).card := by
  classical
  obtain ⟨t,ht,match_t⟩ := yes
  let label := fun p : Equiv.Perm I => fun i => x (p i)
  let Q := P.filter fun p => ∀ i, x (p i) = y i
  have each (z : I → B) : (P.filter fun p => label p = z).card ≤ Q.card := by
    by_cases h : (P.filter fun p => label p = z).Nonempty
    · obtain ⟨s,hs⟩ := h
      obtain ⟨hs,sz⟩ := mem_filter.mp hs
      let r := t.trans s.symm
      apply card_le_card_of_injOn (fun p => r.trans p)
      · intro p hp
        obtain ⟨hp,pz⟩ := mem_filter.mp hp
        apply mem_filter.mpr
        constructor
        · apply (spec _).mpr
          intro i
          change a (p (r i)) = b i
          rw [(spec p).mp hp,← (spec s).mp hs]
          simpa [r] using (spec t).mp ht i
        · intro i
          have eq : x (p (r i)) = x (s (r i)) := congrFun (pz.trans sz.symm) (r i)
          exact eq.trans (by simpa [r] using match_t i)
      · intro p _ q _ eq
        apply Equiv.ext
        intro j
        obtain ⟨i,rfl⟩ := r.surjective j
        exact congrArg (fun v : Equiv.Perm I => v i) eq
    · simp [not_nonempty_iff_eq_empty.mp h]
  calc
    P.card = ∑ z, (P.filter fun p => label p = z).card :=
      card_eq_sum_card_fiberwise fun p _ => mem_univ (label p)
    _ ≤ ∑ _z : I → B, Q.card := sum_le_sum fun z _ => each z
    _ = _ := by simp [Q]

/-- Sums of the incidence table in both orientations, allowing any
    child set C. A good permutation supports at least t children. -/
theorem count {W : Type} (P : Finset (Equiv.Perm I)) (a b : I → A)
    (spec : ∀ p : Equiv.Perm I, p ∈ P ↔ ∀ i, a (p i) = b i)
    (C : Finset W) (x y : W → I → B)
    (exists_match : ∀ w ∈ C, ∃ t ∈ P, ∀ i, x w (t i) = y w i)
    (t u : ℕ)
    (cap : ∀ p ∈ P, (C.filter fun w => ∀ i, x w (p i) = y w i).card ≤ u) :
    let good := P.filter fun p => t ≤ (C.filter fun w => ∀ i, x w (p i) = y w i).card
    C.card * P.card ≤ Fintype.card (I → B) * (P.card * t + good.card * u) := by
  classical
  let ok := fun (p : Equiv.Perm I) (w : W) => ∀ i, x w (p i) = y w i
  let size := fun p => (C.filter (ok p)).card
  let good := P.filter fun p => t ≤ size p
  let M := Fintype.card (I → B)
  have flip : (∑ w ∈ C, (P.filter fun p => ok p w).card) = ∑ p ∈ P, size p := by
    simp only [size,card_filter]
    rw [sum_comm]
  have side : ∑ p ∈ P, size p ≤ P.card * t + good.card * u := by
    calc
      _ ≤ ∑ p ∈ P, (t + if t ≤ size p then u else 0) := by
        apply sum_le_sum
        intro p hp
        have h : size p ≤ u := cap p hp
        split <;> omega
      _ = _ := by simp [sum_add_distrib,← sum_filter,good]
  calc
    C.card * P.card = ∑ _ ∈ C, P.card := by simp
    _ ≤ ∑ w ∈ C, M * (P.filter fun p => ok p w).card :=
      sum_le_sum fun w hw => extend P a b spec (x w) (y w) (exists_match w hw)
    _ = M * ∑ p ∈ P, size p := by rw [← mul_sum,flip]
    _ ≤ _ := Nat.mul_le_mul_left M side

#print axioms realize
#print axioms extend
#print axioms count
end Extensions
