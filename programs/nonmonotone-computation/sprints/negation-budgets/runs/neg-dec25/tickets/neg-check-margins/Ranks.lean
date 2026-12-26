import Std

/- One-cut recovery from an exact circuit's numerical transcript rank.
   A profile uses only coordinates less than t. The others stay at z. -/
namespace MarginCheck
variable {α : Type}

def fill (x : Nat → α) (j : Nat) (a : α) : Nat → α :=
  fun k => if j = k then a else x k

def clean (f : α → Bool) (z : α) (x : Nat → α) (j : Nat) : Prop :=
  (∀ k, f (x k) = false) ∧ (∀ k, j ≤ k → x k = z)

/-- If there are t blocks and only t rank values, a single cut recovers f.
    The rank needs to increase weakly only on changing a fresh block from z.
    spec is the OR condition on inputs with a single block under test. -/
theorem recover (t : Nat) (f : α → Bool) (z : α) (hz : f z = false)
    (R Y : (Nat → α) → Nat)
    (bound : ∀ x, R x < t)
    (mono : ∀ x j a, j < t → clean f z x j → R x ≤ R (fill x j a))
    (spec : ∀ x j a, j < t → clean f z x j → Y (fill x j a) = (f a).toNat) :
    ∃ j < t, ∃ x, clean f z x j ∧ ∀ a, f a = true ↔
      2 * R x + 1 ≤ 2 * R (fill x j a) + Y (fill x j a) := by
  apply Classical.byContradiction
  intro no
  have rise : ∀ j ≤ t, ∃ x, clean f z x j ∧ j ≤ R x := by
    intro j
    induction j with
    | zero =>
      intro _
      exact ⟨fun _ => z, ⟨fun _ => hz, fun _ _ => rfl⟩, Nat.zero_le _⟩
    | succ j ih =>
      intro hj
      obtain ⟨x, good, high⟩ := ih (by omega)
      have lt : j < t := by omega
      have fail : ¬ ∀ a, f a = true ↔
          2 * R x + 1 ≤ 2 * R (fill x j a) + Y (fill x j a) :=
        fun h => no ⟨j, lt, x, good, h⟩
      obtain ⟨a, ha⟩ := Classical.not_forall.mp fail
      have inc := mono x j a lt good
      rw [spec x j a lt good] at ha
      have negative : f a = false := by
        cases yes : f a with
        | false => rfl
        | true =>
          rw [yes] at ha
          simp only [Bool.toNat_true, true_iff] at ha
          omega
      rw [negative] at ha
      simp only [Bool.false_eq_true, Bool.toNat_false, Nat.add_zero, false_iff,
        Classical.not_not] at ha
      refine ⟨fill x j a, ⟨?_, ?_⟩, by omega⟩
      · intro k
        unfold fill
        split
        · exact negative
        · exact good.1 k
      · intro k hk
        simp [fill, show j ≠ k by omega, good.2 k (by omega)]
  obtain ⟨x, _, hx⟩ := rise t (Nat.le_refl _)
  exact Nat.not_le_of_lt (bound x) hx

#print axioms recover
end MarginCheck
