import Std

/-! Algebra of row sampling and repeated independent column selection. -/
namespace Alternation.Price

/-- For coincidence frequency z/a, clear a² in the binomial second moment. -/
theorem moment (a d z c : Nat) (cap : d*z ≤ c*a) :
    d*z*a + d*(d-1)*z*z ≤ (1+c)*(d*z*a) := by
  have b := Nat.le_trans (Nat.mul_le_mul_right z (Nat.sub_le d 1)) cap
  calc
    _ = d*z*a + d*z*((d-1)*z) := by ac_rfl
    _ ≤ d*z*a + d*z*(c*a) := Nat.add_le_add_left (Nat.mul_le_mul_left _ b) _
    _ = _ := by rw [Nat.add_mul, Nat.one_mul]; ac_rfl

/-- The trace estimate forces one of the two competing bounds. -/
theorem splitRank (tr energy diag off r : Nat)
    (gram : tr*tr ≤ r*energy)
    (bound : energy ≤ diag+off) :
    tr*tr ≤ 2*(r*diag) ∨ tr*tr ≤ 2*(r*off) := by
  have a := Nat.le_trans gram (Nat.mul_le_mul_left r bound)
  rw [Nat.mul_add] at a
  omega

/- An abstract state records the unused columns. A legal step
extracts one independent tuple and removes it from the state. -/
variable {α : Type}

inductive Steps (next : α → α → Prop) : Nat → α → Prop where
  | done (s) : Steps next 0 s
  | take {t s p} : next s p → Steps next t p → Steps next (t+1) s

theorem pack (size : α → Nat) (base width : Nat) (next : α → α → Prop)
    (enough : ∀ s, base ≤ size s → ∃ p, next s p ∧ size s ≤ size p + width)
    (n : Nat) (s : α) (space : base + n*width ≤ size s) :
    Steps next n s := by
  induction n generalizing s with
  | zero => exact .done _
  | succ n ih =>
    rw [Nat.succ_mul] at space
    obtain ⟨p, edge, residual⟩ := enough s (by omega)
    exact .take edge (ih p (by omega))

#print axioms moment
#print axioms splitRank
#print axioms pack
end Alternation.Price
