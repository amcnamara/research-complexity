import Mathlib.Data.Nat.Find

/-!
Combine two terminating Boolean tests. Counts are indexed from zero,
so index j means a request for j+1 starts of each sign. Only the list,
the fixed-count test and the finite certificate verifier are run. The
existence of a single rule and an unknown certificate are proof data.
-/
namespace JointSearch

variable {R : Type}

theorem common (G : R → ℕ → Prop) (down : ∀ r i j, i ≤ j → G r j → G r i)
    (rules : List R) (cover : ∀ j, ∃ r ∈ rules, G r j) :
    ∃ r ∈ rules, ∀ i, G r i := by
  induction rules with
  | nil => simp at cover
  | cons r rs ih =>
    by_cases good : ∀ i, G r i
    · exact ⟨r, List.mem_cons_self, good⟩
    · obtain ⟨i, no⟩ := not_forall.mp good
      have rest (j : ℕ) : ∃ s ∈ rs, G s j := by
        obtain ⟨s, mem, succeeds⟩ := cover (max i j)
        rcases List.mem_cons.mp mem with same | inside
        · subst s
          exact (no (down r i _ (le_max_left _ _) succeeds)).elim
        · exact ⟨s, inside, down s j _ (le_max_right _ _) succeeds⟩
      obtain ⟨s, mem, ok⟩ := ih rest
      exact ⟨s, List.mem_cons_of_mem _ mem, ok⟩

structure Tests (R : Type) where
  rules : List R
  feasible : ℕ → Bool
  verify : R → ℕ → Bool
  genuine : R → ℕ → Prop
  down : ∀ r i j, i ≤ j → genuine r j → genuine r i
  select : (∀ i, feasible i = true) → ∀ j, ∃ r ∈ rules, genuine r j
  realize : ∀ r ∈ rules, ∀ j, genuine r j → feasible j = true
  certificate : ∀ r ∈ rules, (∀ j, genuine r j) ↔ ∃ n, verify r n = true

namespace Tests
variable (X : Tests R)

def positive (n : ℕ) := X.rules.any fun r => X.verify r n
def stop (n : ℕ) := !X.feasible n || X.positive n

lemma exactPositive :
    (∃ n, X.positive n = true) ↔ ∀ j, X.feasible j = true := by
  constructor
  · rintro ⟨n, ok⟩
    obtain ⟨r, mem, pass⟩ := List.any_eq_true.mp ok
    exact fun j => X.realize r mem j ((X.certificate r mem).mpr ⟨n, pass⟩ j)
  · intro h
    obtain ⟨r, mem, all⟩ := common X.genuine X.down X.rules (X.select h)
    obtain ⟨n, pass⟩ := (X.certificate r mem).mp all
    exact ⟨n, List.any_eq_true.mpr ⟨r, mem, pass⟩⟩

theorem terminates : ∃ n, X.stop n = true := by
  by_cases all : ∀ j, X.feasible j = true
  · obtain ⟨n, ok⟩ := X.exactPositive.mpr all
    exact ⟨n, by simp [stop, ok]⟩
  · obtain ⟨n, fail⟩ := not_forall.mp all
    exact ⟨n, by simp [stop, fail]⟩

def index : ℕ := Nat.find X.terminates
def verdict := X.feasible X.index
def bound := X.index + 1

theorem correct : X.verdict = true ↔ ∀ j, X.feasible j = true := by
  constructor
  · intro yes
    have done : X.stop X.index = true := Nat.find_spec X.terminates
    unfold verdict at yes
    exact X.exactPositive.mp ⟨X.index, by simpa [stop, yes] using done⟩
  · intro all
    exact all _

theorem firstFailure (neg : ¬∀ j, X.feasible j = true) :
    X.feasible (X.bound - 1) = false ∧
      ∀ j, j+1 < X.bound → X.feasible j = true := by
  constructor
  · have no : X.verdict ≠ true := fun h => neg (X.correct.mp h)
    simpa [verdict, bound] using no
  · intro j hj
    have earlier : j < X.index := Nat.lt_of_succ_lt_succ hj
    have running : X.stop j ≠ true := Nat.find_min X.terminates earlier
    by_contra bad
    simp at bad
    exact running (by simp [stop, bad])

#print axioms common
#print axioms terminates
#print axioms correct
#print axioms firstFailure
end Tests
end JointSearch
