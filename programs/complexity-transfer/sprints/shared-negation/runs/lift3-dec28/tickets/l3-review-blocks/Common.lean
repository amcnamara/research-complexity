import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Nat.Basic

/-!
One list for all queries by successive averaging with integer weights.
A query is a mask and a mark. A test index specifies the outer trial,
version and ordered sample of terminal positions. Indices may repeat.
-/
namespace BlockReview
open Finset

variable {Q I : Type} (queries : Finset Q) (tests : Finset I)
  (err : Q → I → Bool)

def misses (q : Q) (xs : List I) := (xs.filter (err q)).length

def potential (xs : List I) : ℕ := ∑ q ∈ queries, 3 ^ misses err q xs

theorem mass (q : Q) (few : 4 * (tests.filter fun i => err q i).card ≤ tests.card) :
    (∑ i ∈ tests, (2 : ℕ) * 3 ^ (if err q i then 1 else 0 : ℕ)) ≤ 3 * tests.card := by
  have term (i : I) : (2 : ℕ) * 3 ^ (if err q i then 1 else 0 : ℕ) =
      2 + (if err q i then 4 else 0) := by cases h : err q i <;> decide
  simp_rw [term]
  rw [sum_add_distrib, ← sum_filter, sum_const, sum_const]
  change tests.card * 2 + (tests.filter fun i => err q i).card * 4 ≤ 3 * tests.card
  omega

theorem improve (xs : List I) (nonempty : tests.Nonempty)
    (hit : ∀ q ∈ queries, 4 * (tests.filter fun i => err q i).card ≤ tests.card) :
    ∃ i ∈ tests, 2 * potential queries err (i :: xs) ≤ 3 * potential queries err xs := by
  have average : (∑ i ∈ tests, 2 * potential queries err (i :: xs)) ≤
      ∑ _i ∈ tests, 3 * potential queries err xs := by
    unfold potential
    simp_rw [mul_sum]
    rw [sum_comm, sum_comm (s := tests)]
    refine sum_le_sum fun q hq => ?_
    have step (i : I) : misses err q (i :: xs) =
        (if err q i then 1 else 0) + misses err q xs := by
      unfold misses
      cases h : err q i <;> simp [h, Nat.add_comm]
    simp_rw [step, pow_add, ← mul_assoc]
    rw [← sum_mul, sum_const]
    have h := Nat.mul_le_mul_right (3 ^ misses err q xs) (mass tests err q (hit q hq))
    rw [Nat.mul_comm 3 tests.card, mul_assoc] at h
    exact h
  by_contra no
  apply (not_lt.mpr average)
  exact sum_lt_sum_of_nonempty nonempty fun i hi =>
    lt_of_not_ge (fun h => no ⟨i, hi, h⟩)

theorem fixedList (h : ℕ) (nonempty : tests.Nonempty)
    (hit : ∀ q ∈ queries, 4 * (tests.filter fun i => err q i).card ≤ tests.card) :
    ∃ xs : List I, xs.length = h ∧ (∀ i ∈ xs, i ∈ tests) ∧
      2^h * potential queries err xs ≤ 3^h * queries.card := by
  induction h with
  | zero =>
    refine ⟨[], rfl, by simp, ?_⟩
    simp [potential, misses]
  | succ h ih =>
    obtain ⟨xs, len, sub, good⟩ := ih
    obtain ⟨i, hi, next⟩ := improve queries tests err xs nonempty hit
    refine ⟨i :: xs, by simp [len], ?_, ?_⟩
    · intro j hj
      rcases List.mem_cons.mp hj with rfl | hmem
      · exact hi
      · exact sub j hmem
    · rw [pow_succ, mul_assoc, pow_succ' 3, mul_assoc]
      refine le_trans (Nat.mul_le_mul_left (2^h) next) ?_
      rw [mul_left_comm]
      exact Nat.mul_le_mul_left 3 good

theorem simultaneous (h : ℕ) (nonempty : tests.Nonempty)
    (hit : ∀ q ∈ queries, 4 * (tests.filter fun i => err q i).card ≤ tests.card)
    (budget : 3^h * queries.card < 2^h * 3^((h+1)/2)) :
    ∃ xs : List I, xs.length = h ∧ (∀ i ∈ xs, i ∈ tests) ∧
      ∀ q ∈ queries, 2 * misses err q xs < h := by
  obtain ⟨xs, len, sub, ok⟩ := fixedList queries tests err h nonempty hit
  refine ⟨xs, len, sub, fun q hq => ?_⟩
  by_contra wrong
  have large : (h+1)/2 ≤ misses err q xs := by omega
  have lower : 3^((h+1)/2) ≤ potential queries err xs := by
    refine le_trans (Nat.pow_le_pow_right (by decide : 0 < 3) large) ?_
    exact single_le_sum (f := fun y => 3 ^ misses err y xs) (fun _ _ => Nat.zero_le _) hq
  exact (not_lt_of_ge (Nat.mul_le_mul_left _ lower)) (lt_of_le_of_lt ok budget)

/-- Six times the number of bits identifying a query, plus one,
    suffices. This is a convenience bound on list length. -/
theorem linear (k : ℕ) (nonempty : tests.Nonempty) (size : queries.card ≤ 2^k)
    (hit : ∀ q ∈ queries, 4 * (tests.filter fun i => err q i).card ≤ tests.card) :
    ∃ xs : List I, xs.length = 6*k+1 ∧ (∀ i ∈ xs, i ∈ tests) ∧
      ∀ q ∈ queries, 2 * misses err q xs < 6*k+1 := by
  apply simultaneous queries tests err (6*k+1) nonempty hit
  rw [show (6*k+1+1)/2 = 3*k+1 by omega]
  refine lt_of_le_of_lt (Nat.mul_le_mul_left _ size) ?_
  have lhs : 3^(6*k+1) * 2^k = 3 * (3^6 * 2)^k := by
    rw [pow_succ', pow_mul, mul_assoc, mul_pow]
  have rhs : 2^(6*k+1) * 3^(3*k+1) = 6 * (2^6 * 3^3)^k := by
    rw [pow_succ', pow_succ' 3, pow_mul, pow_mul, mul_mul_mul_comm, mul_pow, show 2 * 3 = (6 : ℕ) by decide]
  rw [lhs, rhs]
  have a := Nat.pow_le_pow_left (by decide : 3^6*2 ≤ 2^6*3^3) k
  have p := Nat.pow_pos (n := k) (by decide : 0 < 2^6*3^3)
  omega

#print axioms mass
#print axioms improve
#print axioms fixedList
#print axioms simultaneous
#print axioms linear
end BlockReview
