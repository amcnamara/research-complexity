import Std

/- One work edge can be expensive in the read, the return, or both.
   Counts here are truncated at an observation chosen on the reference. -/
namespace WeightedReturn

def count (p : Nat → Prop) [DecidablePred p] (xs : List Nat) : Nat :=
  (xs.filter (fun x => decide (p x))).length

theorem cover (read later : Nat → Nat) (a u : Nat) (xs : List Nat)
    (blocked : ∀ x ∈ xs, a ≤ read x ∨ u ≤ later x) :
    xs.length ≤ count (fun x => a ≤ read x) xs + count (fun x => u ≤ later x) xs := by
  unfold count
  induction xs with
  | nil => simp
  | cons x xs ih =>
    have rest := ih (fun y hy => blocked y (by simp [hy]))
    simp only at rest
    have h := blocked x (by simp)
    by_cases e : a ≤ read x <;> by_cases f : u ≤ later x <;>
      simp only [List.filter_cons, decide_eq_true_eq, List.length_cons] <;>
      simp [e, f] <;> omega

/-- Used separately on the two bands of one tile. -/
theorem port (read later : Nat → Nat) (a u : Nat) (xs : List Nat)
    (few : 2 * count (fun x => a ≤ read x) xs ≤ xs.length)
    (short : 2 * count (fun x => u ≤ later x) xs < xs.length) :
    ∃ e ∈ xs, read e < a ∧ later e < u := by
  apply Classical.byContradiction
  intro fail
  have h := cover read later a u xs (by
    intro e he
    by_cases h : a ≤ read e
    · exact .inl h
    · exact .inr (Nat.le_of_not_lt (fun l => fail ⟨e, he, by omega, l⟩)))
  omega

/-- At any move sample, already cleared tiles cannot carry much original
    advance weight if their crossing lists are disjoint. -/
theorem liveWeight (total live cleared cap per elapsed : Nat)
    (positive : 0 < per)
    (mass : total ≤ live + cleared * cap)
    (charge : cleared * per ≤ elapsed)
    (early : 2 * elapsed * cap ≤ total * per) :
    total ≤ 2 * live := by
  have h := Nat.mul_le_mul_right cap (Nat.mul_le_mul_left 2 charge)
  have hc : 2 * (cleared * cap) ≤ total := by
    apply Nat.le_of_mul_le_mul_right (c:=per) _ positive
    rw [Nat.mul_assoc, Nat.mul_right_comm cleared cap per, ← Nat.mul_assoc]
    exact Nat.le_trans h early
  omega

/-- An update can complete at most two tiles. -/
theorem overshoot (prior add1 add2 cap goal : Nat)
    (before : prior < goal) (one : add1 ≤ cap) (two : add2 ≤ cap) :
    prior + add1 + add2 < goal + 2 * cap := by omega

#print axioms port
#print axioms liveWeight
#print axioms overshoot
end WeightedReturn
