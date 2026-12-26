import Std.Tactic

/- The count of members of a t-uniform family containing D is C D.
   Lists name edge sets. All the density comparisons are squared,
   so n^(3/2) can be represented by its integer square n^3. -/
namespace Core
variable {α : Type} {C : List α → Nat} {base t : Nat}

def Dense (C : List α → Nat) (base : Nat) (D : List α) : Prop :=
  (C [])^2 ≤ (C D)^2 * base^D.length

def SpreadAfter (C : List α → Nat) (base : Nat) (D : List α) : Prop :=
  ∀ E, (D ++ E).Nodup → (C (D ++ E))^2 * base^E.length ≤ (C D)^2

-- No enumeration of subsets is necessary. Length decreases the remaining fuel.
theorem maximalLength (good : List α → Prop) (limit : Nat)
    (bound : ∀ D, good D → D.length ≤ limit)
    (fuel : Nat) (P : List α) (ok : good P) (room : limit ≤ P.length + fuel) :
    ∃ D, good D ∧ ∀ X, good X → X.length ≤ D.length := by
  induction fuel generalizing P with
  | zero =>
    refine ⟨P, ok, fun X h => ?_⟩
    have := bound X h
    omega
  | succ fuel ih =>
    by_cases longer : ∃ X, good X ∧ P.length < X.length
    · obtain ⟨X, hx, len⟩ := longer
      exact ih X hx (by omega)
    · refine ⟨P, ok, fun X h => ?_⟩
      exact Nat.le_of_not_lt (fun hl => longer ⟨X, h, hl⟩)

theorem extract (pos : 0 < base)
    (large : base^t < (C [])^2)
    (uniform : ∀ D, D.Nodup → 0 < C D → D.length ≤ t)
    (simple : ∀ D, D.Nodup → D.length = t → C D ≤ 1) :
    ∃ D, D.Nodup ∧ 0 < C D ∧ D.length < t ∧ SpreadAfter C base D := by
  let good (D : List α) := D.Nodup ∧ Dense C base D
  have nonempty (D) (h : good D) : 0 < C D := by
    have hd := h.2
    unfold Dense at hd
    by_cases zero : C D = 0
    · simp [zero] at hd
      omega
    · omega
  have bound (D) (h : good D) := uniform D h.1 (nonempty D h)
  obtain ⟨D, ok, mx⟩ := maximalLength good t bound t [] (by simp [good, Dense]) (by simp)
  have nd := ok.1
  have hd := ok.2
  unfold Dense at hd
  have size : D.length < t := by
    have := bound D ok
    by_cases eq : D.length = t
    · have one : C D = 1 := by
        have hl := simple D nd eq
        have hp := nonempty D ok
        omega
      simp [one, eq] at hd
      omega
    · omega
  refine ⟨D, nd, nonempty D ok, size, ?_⟩
  intro E distinct
  cases E with
  | nil => simp
  | cons e es =>
    have h : ¬ Dense C base (D ++ e :: es) := by
      intro den
      have bad := mx _ ⟨distinct, den⟩
      simp at bad
      omega
    unfold Dense at h
    have strict := Nat.lt_of_not_ge h
    rw [List.length_append, Nat.add_comm, Nat.pow_add, ← Nat.mul_assoc] at strict
    apply Nat.le_of_mul_le_mul_right _ (Nat.pow_pos (n := D.length) pos)
    exact Nat.le_trans (Nat.le_of_lt strict) hd

/-- If a spread quotient above a proper populated core would force
    insertion of the core, minimal extensions have the required bound. -/
theorem bound (pos : 0 < base)
    (uniform : ∀ D, D.Nodup → 0 < C D → D.length ≤ t)
    (simple : ∀ D, D.Nodup → D.length = t → C D ≤ 1)
    (excluded : ∀ D, D.Nodup → 0 < C D → D.length < t → SpreadAfter C base D → False) :
    (C [])^2 ≤ base^t := by
  apply Nat.le_of_not_lt
  intro large
  obtain ⟨D, nd, hit, small, spread⟩ := extract pos large uniform simple
  exact excluded D nd hit small spread

end Core

#print axioms Core.maximalLength
#print axioms Core.extract
#print axioms Core.bound
