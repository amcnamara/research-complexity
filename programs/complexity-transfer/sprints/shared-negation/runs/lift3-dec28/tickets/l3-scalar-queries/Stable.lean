import Mathlib.Data.Finset.Card
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace ScalarQueries
open Finset

/-- Once the incidence estimate applies to every prospective bad set,
    one closed set works at every later preparation. -/
theorem closedSet {I : Type*} {m : ℕ} (F : Finset I → Finset I)
    (mono : ∀ U V, U ⊆ V → F U ⊆ F V)
    (size : ∀ U, U.card ≤ m → (F U).card ≤ m) :
    ∃ K, K.card ≤ m ∧ F K = K := by
  classical
  suffices grow : ∀ k : ℕ, ∀ U : Finset I, U ⊆ F U → U.card ≤ m →
      m ≤ U.card + k → ∃ K, K.card ≤ m ∧ F K = K by
    exact grow m ∅ (empty_subset _) (by simp) (by simp)
  intro k
  induction k with
  | zero =>
    intro U inc small le
    refine ⟨U, small, ?_⟩
    exact (eq_of_subset_of_card_le inc ((size U small).trans (by omega))).symm
  | succ k ih =>
    intro U inc small le
    by_cases fixed : F U = U
    · exact ⟨U, small, fixed⟩
    · have lt : U.card < (F U).card := by
        by_contra! rev
        exact fixed (eq_of_subset_of_card_le inc rev).symm
      exact ih (F U) (mono _ _ inc) (size U small) (by omega)

/-- Sum over hit destinations even if the same sender is hit on many paths. -/
theorem destinations {I : Type*} {T V : Finset I} (load : I → ℕ)
    {p s B : ℕ} (subset : T ⊆ V) (hits : ∀ i ∈ T, s ≤ 2 * load i)
    (incidences : ∑ i ∈ V, load i ≤ 2 * p * B) :
    T.card * s ≤ 4 * p * B := by
  have sum : ∑ _i ∈ T, s ≤ ∑ i ∈ T, 2 * load i := sum_le_sum hits
  have le := sum_le_sum_of_subset_of_nonneg subset
    (f := load) (fun _ _ _ => Nat.zero_le _)
  simp only [sum_const, Nat.two_mul, sum_add_distrib] at sum
  change T.card * s ≤ (∑ i ∈ T, load i) + ∑ i ∈ T, load i at sum
  have bound := le.trans incidences
  rw [Nat.mul_assoc 4 p B]
  rw [Nat.mul_assoc 2 p B] at bound
  omega

theorem upperSize {I : Type*} [DecidableEq I] {A T : Finset I}
    {p s B : ℕ} (positive : 0 < s) (many : s ≤ p)
    (cut : 1024 * p * B ≤ s*s) (lost : A.card ≤ B)
    (count : T.card*s ≤ 4*p*B) : (A ∪ T).card ≤ s/4 := by
  have cap := card_union_le A T
  have comp : A.card * s ≤ B*p := Nat.mul_le_mul lost many
  rw [Nat.mul_comm B p] at comp
  rw [Nat.mul_assoc 1024 p B] at cut
  rw [Nat.mul_assoc 4 p B] at count
  have step : (A ∪ T).card * s ≤ A.card * s + T.card * s := by
    rw [← Nat.add_mul]
    exact Nat.mul_le_mul_right _ cap
  have clear : 4 * (A ∪ T).card * s ≤ s*s := by
    rw [Nat.mul_assoc]
    omega
  have := Nat.le_of_mul_le_mul_right clear positive
  omega

theorem remaining {s lost damaged : ℕ} (small : lost ≤ s/4)
    (few : 2*damaged < s) : lost+damaged < s := by omega

/-- Nonunique incidences for the proposed set T of at least half as
    many defects would exceed the expansion budget for S union T. -/
theorem shrink {k a u neighbors collisions : ℕ}
    (pos : 0 < k) (big : k ≤ 2*a) (subset : u ≤ 2*k)
    (expands : 125*u ≤ neighbors)
    (budget : collisions + 2*neighbors ≤ 2*(129*u))
    (bad : 65*a ≤ collisions) : False := by omega

#print axioms closedSet
#print axioms destinations
#print axioms upperSize
#print axioms remaining
#print axioms shrink
end ScalarQueries
