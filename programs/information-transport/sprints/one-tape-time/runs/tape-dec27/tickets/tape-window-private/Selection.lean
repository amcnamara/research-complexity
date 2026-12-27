import Mathlib.Algebra.Polynomial.Roots
import Mathlib.Combinatorics.Hall.Finite
import Mathlib.Data.Fintype.Pigeonhole
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Ring

open Finset Polynomial

namespace WindowSelection

/-- One segment squares the preceding monomial modulo U^n - a.
The exponent carried to the next segment remains less than n. -/
def advance {F : Type} [CommRing F] (a : F) (n : ℕ) (p : F × ℕ) : F × ℕ :=
  if 2 * p.2 < n then (p.1 ^ 2, 2 * p.2)
  else (p.1 ^ 2 * a, 2 * p.2 - n)

theorem square_step {F : Type} [CommRing F] {u a : F} {n : ℕ}
    (rel : u ^ n = a) (p : F × ℕ) (hp : p.2 < n) :
    (advance a n p).2 < n ∧
    (advance a n p).1 * u ^ (advance a n p).2 = (p.1 * u ^ p.2) ^ 2 := by
  simp only [advance]
  split
  · rename_i h
    refine ⟨h, ?_⟩
    simp only [mul_pow, ← pow_mul, Nat.mul_comm p.2 2]
  · rename_i h
    constructor
    · change 2 * p.2 - n < n
      omega
    · change p.1 ^ 2 * a * u ^ (2 * p.2 - n) = _
      rw [← rel, mul_assoc, ← pow_add, Nat.add_sub_of_le (le_of_not_gt h)]
      rw [mul_pow, ← pow_mul, Nat.mul_comm p.2 2]

/-- A separating evaluation rule yields distinct records. For any k words,
each coefficient vector defines tests on records and a low-degree polynomial
over an extension. If two tests agree on one word's records, the corresponding
polynomials agree at that word's embedding. This last implication is an
explicit hypothesis, proved for the multilinear tests in the hand argument. -/
theorem select_records {Word Record K L : Type}
    [Finite Word] [DecidableEq Record] [Fintype K] [Nontrivial K] [Field L]
    (choices : Word → Finset Record) (embed : Word → L) (hinj : Function.Injective embed)
    (test : ∀ k : ℕ, (Fin k → K) → Record → K)
    (poly : ∀ k : ℕ, (Fin k → K) → L[X])
    (faithful : ∀ k, Function.Injective (poly k))
    (degree : ∀ k, 0 < k → ∀ c, (poly k c).natDegree < k)
    (transfer : ∀ s : Finset Word, ∀ c d : Fin s.card → K, ∀ w ∈ s,
      (∀ r ∈ choices w, test s.card c r = test s.card d r) →
      (poly s.card c).eval (embed w) = (poly s.card d).eval (embed w)) :
    ∃ f, Function.Injective f ∧ ∀ w, f w ∈ choices w := by
  classical
  apply (all_card_le_biUnion_card_iff_existsInjective' choices).mp
  intro s
  by_contra! small
  let U := s.biUnion choices
  let values : (Fin s.card → K) → (U → K) := fun c r => test s.card c r.val
  have fewer : Fintype.card (U → K) < Fintype.card (Fin s.card → K) := by
    rw [Fintype.card_fun, Fintype.card_fun, Fintype.card_fin, Fintype.card_coe]
    exact Nat.pow_lt_pow_right Fintype.one_lt_card small
  obtain ⟨c, d, diff, equal⟩ := Fintype.exists_ne_map_eq_of_card_lt values fewer
  let P := poly s.card c - poly s.card d
  have ne : P ≠ 0 := sub_ne_zero.mpr ((faithful s.card).ne diff)
  have many : s.card ≤ P.roots.toFinset.card := by
    apply card_le_card_of_injOn embed _ hinj.injOn
    intro w hw
    rw [Multiset.mem_toFinset, mem_roots ne]
    change eval (embed w) (poly s.card c - poly s.card d) = 0
    rw [eval_sub, sub_eq_zero]
    apply transfer s c d w hw
    intro r hr
    exact congrFun equal (⟨r, mem_biUnion.mpr ⟨w, hw, hr⟩⟩ : U)
  have pos := lt_of_le_of_lt (Nat.zero_le _) small
  have impossible : s.card < s.card := calc
    s.card ≤ P.roots.toFinset.card := many
    _ ≤ P.roots.card := Multiset.toFinset_card_le _
    _ ≤ P.natDegree := card_roots' P
    _ ≤ _ := natDegree_sub_le (poly s.card c) (poly s.card d)
    _ < s.card := max_lt (degree _ pos _) (degree _ pos _)
  exact (lt_irrefl _) impossible

#print axioms square_step
#print axioms select_records
end WindowSelection
