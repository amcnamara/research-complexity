import Std.Tactic

/-!
Numerical and logical parts of residues.md. The off-block signed
simulations, sorting networks and asymptotic counts are separate.
-/
namespace OddResidues

/-- The loss when a count c is rounded down to residue r. -/
def loss (c r g : Nat) : Nat := (c + (g+1) - r) % (g+1)

theorem realized (c g : Nat) : loss c (c % (g+1)) g = 0 := by
  have hh : c % (g+1) < g+1 := Nat.mod_lt _ (by omega)
  have h : c + (g+1) - c % (g+1) = (g+1) * (c / (g+1) + 1) := by
    rw [Nat.mul_add, Nat.mul_one]
    have := Nat.mod_add_div c (g+1)
    omega
  unfold loss
  rw [h, Nat.mul_mod_right]

theorem belowStep (c r g : Nat) (hr : r ≤ g) (hc : 0 < c)
    (step : loss c r g = 0) : loss (c-1) r g = g := by
  unfold loss at *
  have h : c + (g+1) - r = ((c-1) + (g+1) - r) + 1 := by omega
  rw [h, Nat.add_mod] at step
  have ht := Nat.mod_lt ((c-1)+(g+1)-r) (show 0 < g+1 by omega)
  by_cases hz : g = 0
  · omega
  apply Classical.byContradiction
  intro hne
  rw [Nat.mod_eq_of_lt (show 1 < g+1 by omega),
      Nat.mod_eq_of_lt (show ((c-1)+(g+1)-r) % (g+1) + 1 < g+1 by omega)] at step
  omega

/-- Total rounded value is the actual weight minus the sum of losses.
    The profile residue condition forces that sum congruent to the excess. -/
theorem saturated (losses : List Nat) (g excess : Nat) (range : excess ≤ g)
    (guard : losses.sum ≤ excess)
    (residue : losses.sum % (g+1) = excess % (g+1)) :
    losses.sum = excess := by
  rwa [Nat.mod_eq_of_lt (show losses.sum < g+1 by omega),
       Nat.mod_eq_of_lt (show excess < g+1 by omega)] at residue

theorem few (losses : List Nat) :
    (losses.filter (fun x => decide (0 < x))).length ≤ losses.sum := by
  induction losses with
  | nil => simp
  | cons a xs ih =>
    by_cases h : 0 < a
    · simp only [List.filter_cons, decide_eq_true h, if_true, List.length_cons, List.sum_cons]
      omega
    · simp only [List.filter_cons, decide_eq_false h, Bool.false_eq_true, if_false, List.sum_cons]
      omega

/-- In any clean block of a saturated profile, the deletion guard
    supplies the required negative sign at each position. -/
theorem sign (c r g rest H weight : Nat) (bit : Bool)
    (hr : r ≤ g) (hw : c ≤ weight) (hb : bit = true → 0 < c)
    (clean : loss c r g = 0)
    (sat : H + rest + loss c r g = weight) :
    let bitval := if bit then 1 else 0
    H + rest + loss (c-bitval) r g ≤ weight-bitval ↔ bit = false := by
  cases bit with
  | false => simp [clean] at *; omega
  | true =>
    have pos := hb rfl
    have h := belowStep c r g hr pos clean
    simp [h]
    omega

/-- Logical aggregation. P and N are two possibly unrelated words.
    The hypotheses on passing profiles are supplied by the block count
    and exact two-sign computation on a clean complement. -/
def out {R J : Type} (pass : R → Prop) (test : R → J → Prop) :=
  ∃ r, pass r ∧ ∀ j, test r j

theorem aggregate {R J : Type} (passP passN : R → Prop)
    (testP testN : R → J → Prop) (qP qN : J → Prop)
    (one : ∃ r, passP r ∧ ∀ j, qP j → testP r j)
    (cover : ∀ r, passN r → ∃ j, testN r j → qN j) :
    ((∀ j, qP j) → out passP testP) ∧ (out passN testN → ∃ j, qN j) := by
  constructor
  · intro ok
    obtain ⟨r, hr, h⟩ := one
    exact ⟨r, hr, fun j => h j (ok j)⟩
  · rintro ⟨r, hr, h⟩
    obtain ⟨j, hj⟩ := cover r hr
    exact ⟨j, hj (h j)⟩

#print axioms realized
#print axioms belowStep
#print axioms saturated
#print axioms few
#print axioms sign
#print axioms aggregate
end OddResidues
