import Std

/-!
A separating set certifies failure of the old count profile.
All counts are on lists of positions. Multiplicities are harmless
provided the comparison is made on the same list.
-/
namespace Alternation.Profiles

variable {α τ : Type}

def count (l : List α) (x : α → Bool) := (l.filter x).length

theorem loss {l : List α} {x y : α → Bool} {v : α}
    (mem : v ∈ l) (present : x v = true) (absent : y v = false)
    (noGain : ∀ z ∈ l, y z = true → x z = true) :
    count l y < count l x := by
  have bound : ∀ t : List α, (∀ z ∈ t, y z = true → x z = true) →
      count t y ≤ count t x := by
    intro t
    induction t with
    | nil => simp [count]
    | cons a t ih =>
      intro h
      have h1 := ih (fun z hz => h z (by simp [hz]))
      have h2 := h a (by simp)
      unfold count at *
      cases p : x a <;> cases q : y a <;> simp [p,q] at * <;> omega
  induction l with
  | nil => simp at mem
  | cons a l ih =>
    have part := fun z hz => noGain z (List.mem_cons_of_mem a hz)
    rcases List.mem_cons.mp mem with eq|m
    · subst a
      have h := bound l part
      unfold count at *
      simp [present, absent]
      omega
    · have ht := ih m part
      have hp := noGain a (by simp)
      unfold count at *
      cases p : x a <;> cases q : y a <;> simp [p,q] at * <;> omega

def gate (buckets : τ → List α) (a : τ → Nat) (y : α → Bool) :=
    ∀ t, a t ≤ count (buckets t) y

/-- All alternatives inside the requirement can change. Only the
prescribed counts are kept. -/
theorem reject {x y : α → Bool} {v : α} (buckets : τ → List α)
    (separator : ∃ t, v ∈ buckets t ∧ ∀ z ∈ buckets t, y z = true → x z = true)
    (present : x v = true) (absent : y v = false) :
    ¬gate buckets (fun t => count (buckets t) x) y := by
  obtain ⟨t,h,g⟩ := separator
  intro pass
  exact Nat.not_le_of_gt (loss h present absent g) (pass t)

theorem tight (as xs : List Nat) (same : as.length = xs.length)
    (le : ∀ i : Nat, as[i]? ≤ xs[i]?) (total : xs.sum ≤ as.sum) :
    as = xs := by
  induction as generalizing xs with
  | nil => simpa using same.symm
  | cons a as ih =>
    cases xs with
    | nil => simp at same
    | cons b bs =>
      have p : a ≤ b := by simpa using le 0
      have q : ∀ i : Nat, as[i]? ≤ bs[i]? := fun i => by simpa using le (i+1)
      have lengths : as.length = bs.length := by simpa using same
      have ge : as.sum ≤ bs.sum := by
        clear ih same total le
        induction as generalizing bs with
        | nil => simp
        | cons c cs ind =>
          cases bs with
          | nil => simp at lengths
          | cons d ds =>
            have r : c ≤ d := by simpa using q 0
            have h := ind ds (fun i => by simpa using q (i+1)) (by simpa using lengths)
            simp only [List.sum_cons]
            omega
      simp only [List.sum_cons] at total
      have e := ih bs lengths q (by omega)
      rw [e, show a = b by omega]

#print axioms loss
#print axioms reject
#print axioms tight
end Alternation.Profiles
