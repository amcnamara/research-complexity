import Std

/-! A standalone binary swap with inactive input and no interior
failures cannot be routed exactly through a strip of the bare pyramid. -/
namespace Patch

theorem meet (h : Nat) (left right : Nat → Nat)
    (start : left 0 < right 0) (finish : right h < left h)
    (move : ∀ i, i < h → left (i+1) ≤ left i + 1 ∧ right i ≤ right (i+1)) :
    ∃ i, i ≤ h ∧ left i = right i := by
  apply Classical.byContradiction
  intro never
  have stays : ∀ i, i ≤ h → left i < right i := by
    intro i
    induction i with
    | zero => intro; exact start
    | succ i ih =>
      intro hi
      have h₁ := ih (by omega)
      have h₂ := move i hi
      have ne : left (i+1) ≠ right (i+1) := fun e => never ⟨_, hi, e⟩
      omega
  exact Nat.lt_asymm finish (stays h (Nat.le_refl _))

/-- table c d uses Bob d to select one of the two test columns.
a and b are the choices transmitting opposite signals, u is unused. -/
theorem three (table : Bool → Bool → Bool) (a b u : Bool)
    (left : table a false = true) (leftOff : table a true = false)
    (right : table b true = true)
    (idle₁ : table u false = false) (idle₂ : table u true = false) : False := by
  have h₁ : a ≠ b := fun e => by rw [e, right] at leftOff; contradiction
  have h₂ : a ≠ u := fun e => by rw [e, idle₁] at left; contradiction
  have h₃ : b ≠ u := fun e => by rw [e, idle₂] at right; contradiction
  cases a <;> cases b <;> cases u <;> simp_all

/-- A and B are the two active Alice inputs. Off-column output zeros
and propagation have already forced zeros at the interior nodes. -/
theorem impossible (h : Nat) (left right : Nat → Nat)
    (start : left 0 < right 0) (finish : right h < left h)
    (move : ∀ i, i < h → left (i+1) ≤ left i + 1 ∧ right i ≤ right (i+1))
    (table : Nat → Nat → Bool → Bool → Bool)
    (A B idle : Nat → Nat → Bool)
    (L : ∀ i, i ≤ h → table i (left i) (A i (left i)) false = true)
    (R : ∀ i, i ≤ h → table i (right i) (B i (right i)) true = true)
    (off : ∀ i, i ≤ h → table i (left i) (A i (left i)) true = false)
    (zero : ∀ i, i ≤ h → ∀ d, table i (left i) (idle i (left i)) d = false) : False := by
  obtain ⟨i, bound, eq⟩ := meet h left right start finish move
  have hi := R i bound
  rw [← eq] at hi
  exact three _ _ _ _ (L i bound) (off i bound) hi (zero i bound false) (zero i bound true)

#print axioms meet
#print axioms three
#print axioms impossible
end Patch
