import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Real.Basic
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

/-- A narrow term under a fixed seed expands to a table of admissible
raw rows. A killed term has the empty table. -/
theorem tableCost {X : Type*} (Q : (X → ℝ) →ₗ[ℝ] ℝ)
    (p : X → ℝ) (m q : ℕ)
    (table : ∃ A : Finset (X → ℝ), A.card ≤ 2^q ∧ (∑ f ∈ A, f) = p ∧
      ∀ f ∈ A, 2^m * |Q f| ≤ 1) :
    2^m * |Q p| ≤ 2^q := by
  obtain ⟨A, ha, rfl, hb⟩ := table
  rw [map_sum]
  calc
    _ ≤ 2^m * ∑ f ∈ A, |Q f| :=
      mul_le_mul_of_nonneg_left (abs_sum_le_sum_abs _ _) (by positivity)
    _ ≤ ∑ _f ∈ A, (1 : ℝ) := by rw [mul_sum]; exact sum_le_sum hb
    _ = (A.card : ℝ) := by simp
    _ ≤ 2^q := by exact_mod_cast ha

/-- No signs or integrality restrictions on the weights. Here k is
the number of selected disjoint tests for a wide term. -/
theorem tradeoff [Nonempty Ω] {X T : Type*}
    (terms : Finset T) (w : T → ℝ) (p : T → Ω → X → ℝ)
    (bad : T → Finset Ω) (Q : (X → ℝ) →ₗ[ℝ] ℝ) (m q k : ℕ)
    (unitQ : Q 1 = 1) (exactOn : ∀ y, ∑ t ∈ terms, w t • p t y = 1)
    (few : ∀ t ∈ terms, 4^k * (bad t).card ≤ 3^k * Fintype.card Ω)
    (table : ∀ t ∈ terms, ∀ y ∉ bad t, ∃ A : Finset (X → ℝ),
      A.card ≤ 2^q ∧ (∑ f ∈ A, f) = p t y ∧ ∀ f ∈ A, 2^m * |Q f| ≤ 1) :
    4^k ≤ terms.card * 3^k ∨ (2:ℝ)^m ≤ 2^q * ∑ t ∈ terms, |w t| := by
  classical
  by_cases high : 4^k ≤ terms.card * 3^k
  · exact Or.inl high
  right
  obtain ⟨y, hy⟩ := simultaneous terms bad k (lt_of_not_ge high) few
  have norm : ∑ t ∈ terms, w t * Q (p t y) = 1 := by
    simpa [map_sum] using (congrArg Q (exactOn y)).trans unitQ
  calc
    _ = 2^m * |∑ t ∈ terms, w t * Q (p t y)| := by rw [norm, abs_one, mul_one]
    _ ≤ 2^m * ∑ t ∈ terms, |w t * Q (p t y)| :=
      mul_le_mul_of_nonneg_left (abs_sum_le_sum_abs _ _) (by positivity)
    _ ≤ _ := by
      rw [mul_sum, mul_sum]
      refine sum_le_sum fun t ht => ?_
      rw [abs_mul, mul_left_comm, mul_comm (2^q : ℝ)]
      exact mul_le_mul_of_nonneg_left
        (tableCost Q _ m q (table t ht y (hy t ht))) (abs_nonneg _)

#print axioms tableCost
#print axioms tradeoff

#print axioms oneStep
#print axioms pack
#print axioms simultaneous

end PinTests
