import Mathlib.Data.Nat.Basic

namespace OrderedDecisions

/-- One fixed list of m observed decisions, exhaustive strictly before r.
hit i t means that reading t for the i-th retained name is supported.
The interface never supplies a global assignment of times. -/
structure Prefix (r m : ℕ) where
  hit : ℕ → ℕ → Prop
  inBounds : ∀ i t, hit i t → i < m ∧ t < r
  readable : ∀ i, i < m → ∃ t, hit i t
  earlier : ∀ i t, hit i t → ∀ k, k < i → ∃ u, u < t ∧ hit k u
  /-- The deterministic simulation invariant through t steps with n decisions. -/
  good : ℕ → ℕ → Prop
  start : good 0 0
  /-- A fixed state and reads give either a quiet tick, or a compulsory
  choice. On a choice tick any one name's reading can be combined with a
  reading at t. Knowing which index fires suffices to advance the invariant. -/
  step : ∀ t, t < r → ∀ n, n ≤ m → good t n →
    ((∀ i, ¬hit i t) ∧ good (t+1) n) ∨
    ((∃ i, hit i t) ∧
     (∀ i u, hit i u → ∃ k, hit k t ∧ (i = k → u = t)) ∧
     ((∀ i, hit i t → i = n) → good (t+1) (n+1)))

namespace Prefix

variable {r m : ℕ} (P : Prefix r m)

/-- Every possible individual reading is on the correct side of the cut. -/
def aligned (t n : ℕ) : Prop :=
  ∀ i u, P.hit i u → (i < n ↔ u < t)

theorem consume (t : ℕ) (ht : t ≤ r) :
    ∃ n, n ≤ m ∧ P.good t n ∧ P.aligned t n := by
  induction t with
  | zero =>
    exact ⟨0, Nat.zero_le _, P.start, by intro i u _; omega⟩
  | succ t ih =>
    obtain ⟨n, hn, hg, ha⟩ := ih (by omega)
    rcases P.step t ht n hn hg with ⟨silent, nextGood⟩ | ⟨fires, pair, advance⟩
    · refine ⟨n, hn, nextGood, ?_⟩
      intro i u hu
      have old := ha i u hu
      have ne : u ≠ t := fun e => silent i (e ▸ hu)
      omega
    · have only : ∀ i, P.hit i t → i = n := by
        intro i hi
        have lower := ha i t hi
        by_contra h
        obtain ⟨u, hu, hit⟩ := P.earlier i t hi n (by omega)
        have impossible := ha n u hit
        omega
      obtain ⟨i, hi⟩ := fires
      have hi' := only i hi
      have lim := (P.inBounds i t hi).1
      refine ⟨n+1, by omega, advance only, ?_⟩
      intro k u hu
      have old := ha k u hu
      have eqv : k = n ↔ u = t := by
        constructor
        · intro he
          obtain ⟨l, hl, e⟩ := pair k u hu
          exact e (he.trans (only l hl).symm)
        · intro he
          exact only k (he ▸ hu)
      omega

theorem complete : P.good r m := by
  obtain ⟨n, hn, hg, ha⟩ := P.consume r (Nat.le_refl _)
  by_cases h : n = m
  · rw [h] at hg
    exact hg
  exfalso
  obtain ⟨u, hu⟩ := P.readable n (by omega)
  have time := (P.inBounds n u hu).2
  have bound := ha n u hu
  omega

end Prefix

/-- If an excess could first occur at r, the j earlier names would be
exhaustive. The true computation bound forbids its invariant at that cut. -/
theorem excludeExcess (j : ℕ) (excess : ℕ → Prop)
    (extend : ∀ r, excess r → (∀ u < r, ¬excess u) →
      ∃ P : Prefix r j, ¬P.good r j) : ∀ r, ¬excess r := by
  intro r
  induction r using Nat.strong_induction_on with
  | h r ih =>
    intro bad
    obtain ⟨P, hP⟩ := extend r bad ih
    exact hP P.complete

end OrderedDecisions

#print axioms OrderedDecisions.Prefix.consume
#print axioms OrderedDecisions.Prefix.complete
#print axioms OrderedDecisions.excludeExcess
