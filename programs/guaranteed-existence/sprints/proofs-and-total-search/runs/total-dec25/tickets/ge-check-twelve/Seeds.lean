import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic

/-! Count surviving substitutions without a probability or independence axiom.
For each selected literal, four permutations change two pin bits. At least
one image kills the literal and all previous blocker tests are invariant. -/

namespace PinTests
open Finset

variable {I Ω : Type*} [Fintype Ω]

def pass (ok : I → Ω → Bool) (A : Finset I) : Finset Ω := by
  classical
  exact univ.filter fun x => ∀ i ∈ A, ok i x = true

theorem passes (ok : I → Ω → Bool) (A : Finset I) (x : Ω) :
    x ∈ pass ok A ↔ ∀ i ∈ A, ok i x = true := by
  classical
  simp [pass]

theorem oneStep [DecidableEq I] (ok : I → Ω → Bool) (A : Finset I) (i : I)
    (change : Fin 4 → Ω ≃ Ω)
    (miss : ∀ x, ∃ k, ok i (change k x) = false)
    (stable : ∀ j ∈ A, ∀ k x, ok j (change k x) = ok j x) :
    4 * (pass ok (insert i A)).card ≤ 3 * (pass ok A).card := by
  classical
  let live (B : Finset I) (x : Ω) : ℕ := if x ∈ pass ok B then 1 else 0
  have count (B : Finset I) : ∑ x, live B x = (pass ok B).card := by
    simp [live, ← sum_filter]
  have row (x : Ω) : ∑ k, live (insert i A) (change k x) ≤ 3 * live A x := by
    by_cases hx : x ∈ pass ok A
    · obtain ⟨bad, hbad⟩ := miss x
      have absent : change bad x ∉ pass ok (insert i A) := fun h =>
        by have := (passes _ _ _).mp h i (mem_insert_self _ _); simp [hbad] at this
      calc
        _ ≤ ∑ k : Fin 4, if k = bad then 0 else 1 := by
          refine sum_le_sum fun k _ => ?_
          by_cases h : k = bad
          · subst k
            simp [live, absent]
          · simp [live, h]
            split <;> decide
        _ = _ := by
          simp only [live, if_pos hx]
          fin_cases bad <;> decide
    · have absent (k : Fin 4) : change k x ∉ pass ok (insert i A) := by
        intro h
        apply hx
        rw [passes]
        intro j hj
        rw [← stable j hj k x]
        exact (passes _ _ _).mp h j (mem_insert_of_mem hj)
      simp [live, hx, absent]
  calc
    _ = ∑ _k : Fin 4, ∑ x, live (insert i A) x := by simp [count]
    _ = ∑ k : Fin 4, ∑ x, live (insert i A) (change k x) := by
      exact sum_congr rfl fun k _ => ((change k).sum_comp (live (insert i A))).symm
    _ ≤ ∑ x, 3 * live A x := by rw [sum_comm]; exact sum_le_sum fun x _ => row x
    _ = _ := by rw [← mul_sum, count]

theorem pack (ok : I → Ω → Bool) (A : Finset I)
    (change : I → Fin 4 → Ω ≃ Ω)
    (miss : ∀ i ∈ A, ∀ x, ∃ k, ok i (change i k x) = false)
    (stable : ∀ i ∈ A, ∀ j ∈ A, i ≠ j → ∀ k x, ok j (change i k x) = ok j x) :
    4^A.card * (pass ok A).card ≤ 3^A.card * Fintype.card Ω := by
  classical
  induction A using Finset.induction_on with
  | empty => simp [pass]
  | @insert i A hi ih =>
    have a : ∀ j ∈ A, j ∈ insert i A := fun j hj => mem_insert_of_mem hj
    have old := ih (fun j hj => miss j (a j hj))
      (fun j hj l hl => stable j (a j hj) l (a l hl))
    have step := oneStep ok A i (change i) (miss i (mem_insert_self _ _))
      (fun j hj => stable i (mem_insert_self _ _) j (a j hj)
        (by intro h; exact hi (h.symm ▸ hj)))
    rw [card_insert_of_not_mem hi, pow_succ, pow_succ]
    calc
      _ = 4^A.card * (4 * (pass ok (insert i A)).card) := by ring
      _ ≤ 4^A.card * (3 * (pass ok A).card) := Nat.mul_le_mul_left _ step
      _ = 3 * (4^A.card * (pass ok A).card) := by ring
      _ ≤ 3 * (3^A.card * Fintype.card Ω) := Nat.mul_le_mul_left 3 old
      _ = _ := by ring

theorem simultaneous [Nonempty Ω] {T : Type*} (terms : Finset T)
    (live : T → Finset Ω) (k : ℕ)
    (small : terms.card * 3^k < 4^k)
    (each : ∀ t ∈ terms, 4^k * (live t).card ≤ 3^k * Fintype.card Ω) :
    ∃ x : Ω, ∀ t ∈ terms, x ∉ live t := by
  classical
  by_contra! all
  have cover : univ ⊆ terms.biUnion live := fun x _ => mem_biUnion.mpr (all x)
  have bound : 4^k * Fintype.card Ω ≤ terms.card * 3^k * Fintype.card Ω := by
    calc
      _ ≤ 4^k * ∑ t ∈ terms, (live t).card :=
        Nat.mul_le_mul_left _ (by
          rw [← card_univ]
          exact (card_le_card cover).trans card_biUnion_le)
      _ ≤ ∑ _t ∈ terms, 3^k * Fintype.card Ω := by rw [mul_sum]; exact sum_le_sum each
      _ = _ := by simp [mul_assoc]
  exact (not_lt_of_ge bound) (Nat.mul_lt_mul_of_pos_right small Fintype.card_pos)

#print axioms oneStep
#print axioms pack
#print axioms simultaneous

end PinTests
