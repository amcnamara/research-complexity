import Std

/-! Ordered traces and earlier candidates. -/
namespace OrderedTrace

variable {E : Type}

def below (a b : E → Prop) := ∀ e, a e → b e

variable (tr : Nat → E → Prop)

def useful (i : Nat) := ∀ j, j < i → ¬below (tr j) (tr i)

def first (i : Nat) (x : E → Prop) :=
  below (tr i) x ∧ ∀ j, j < i → ¬below (tr j) x

theorem possible (i : Nat) : useful tr i ↔ ∃ x, first tr i x := by
  constructor
  · intro hi
    exact ⟨tr i, fun _ a => a, hi⟩
  · rintro ⟨x, hit, earlier⟩ j lt sub
    exact earlier j lt fun e h => hit e (sub e h)

theorem keepPrefix (x : E → Prop) (n : Nat) :
    (∃ i, i < n ∧ below (tr i) x) ↔ ∃ i, i < n ∧ useful tr i ∧ below (tr i) x := by
  have aux : ∀ k, (∃ i, i < k ∧ below (tr i) x) → ∃ i, i < k ∧ first tr i x := by
    intro k
    induction k with
    | zero => rintro ⟨i, hi, _⟩; omega
    | succ k ih =>
      rintro ⟨i, hi, hit⟩
      by_cases h : ∃ j, j < k ∧ below (tr j) x
      · obtain ⟨j, hj, early⟩ := ih h
        exact ⟨j, by omega, early⟩
      · exact ⟨i, hi, hit, fun j lt a => h ⟨j, by omega, a⟩⟩
  constructor
  · intro h
    obtain ⟨i, hi, f⟩ := aux n h
    exact ⟨i, hi, (possible tr i).mpr ⟨x, f⟩, f.1⟩
  · rintro ⟨i, hi, _, hit⟩
    exact ⟨i, hi, hit⟩

variable (inside : E → Prop)

/-- Every candidate up to the tracked index has a surviving edge outside
the core whenever the useful entry still has one. -/
theorem through (i j : Nat) (hi : useful tr i) (le : j ≤ i)
    (common : ∀ e, inside e → tr j e → tr i e) (out : ¬below (tr i) inside) :
    ∃ e, tr j e ∧ ¬inside e := by
  apply Classical.byContradiction
  intro h
  have sub : below (tr j) inside :=
    fun e he => Classical.byContradiction fun he' => h ⟨e, he, he'⟩
  rcases Nat.eq_or_lt_of_le le with rfl | lt
  · exact out sub
  · exact hi j lt fun e he => common e (sub e he) he

/-- Among useful candidates sharing a core trace, at most one stops here. -/
theorem uniqueStop (i j : Nat) (hi : useful tr i) (hj : useful tr j)
    (common : ∀ e, inside e → (tr j e ↔ tr i e))
    (a : below (tr i) inside) (b : below (tr j) inside) : i = j := by
  rcases Nat.lt_trichotomy i j with lt | eq | gt
  · exact False.elim (hj i lt fun e he => (common e (a e he)).mpr he)
  · exact eq
  · exact False.elim (hi j gt fun e he => (common e (b e he)).mp he)

#print axioms possible
#print axioms keepPrefix
#print axioms through
#print axioms uniqueStop
end OrderedTrace
