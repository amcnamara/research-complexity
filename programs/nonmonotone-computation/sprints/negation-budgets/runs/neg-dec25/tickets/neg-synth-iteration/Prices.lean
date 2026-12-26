import Std

/- Exact integer versions of (6) and the variable-step obstruction
   (7). Ratios of exponents are tested by powering, without logs. -/
namespace Prices

def bill (P : Nat → Nat) : Nat → Nat
  | 0 => 0
  | i+1 => bill P i + P i

def factors (A : Nat → Nat) : Nat → Nat
  | 0 => 1
  | i+1 => factors A i * A i

variable (S : Nat → Nat)

theorem additive (P : Nat → Nat) (n : Nat)
    (step : ∀ i, i < n → S (i+1) ≤ S i + P i) :
    S n ≤ S 0 + bill P n := by
  induction n with
  | zero => simp [bill]
  | succ i ih =>
    have prev := ih fun j hj => step j (by omega)
    have here := step i (by omega)
    rw [bill]
    omega

/-- Denominators and numerators can be the exact old size and old size
    plus the proposed local charge, respectively. -/
theorem ratios (D A : Nat → Nat) (n : Nat)
    (step : ∀ i, i < n → D i * S (i+1) ≤ A i * S i) :
    factors D n * S n ≤ factors A n * S 0 := by
  induction n with
  | zero => simp [factors]
  | succ i ih =>
    have prev := ih fun j hj => step j (by omega)
    rw [factors, factors, Nat.mul_assoc]
    calc
      _ ≤ factors D i * (A i * S i) :=
        Nat.mul_le_mul_left _ (step i (by omega))
      _ = A i * (factors D i * S i) := by ac_rfl
      _ ≤ A i * (factors A i * S 0) := Nat.mul_le_mul_left _ prev
      _ = _ := by ac_rfl

theorem powers (D A : Nat → Nat) (n : Nat)
    (step : ∀ i, i < n → S (i+1) ^ D i ≤ S i ^ A i) :
    S n ^ factors D n ≤ S 0 ^ factors A n := by
  induction n with
  | zero => simp [factors]
  | succ i ih =>
    have prev := ih fun j hj => step j (by omega)
    rw [factors, factors, Nat.mul_comm (factors D i),
      Nat.pow_mul, Nat.pow_mul]
    apply Nat.le_trans (Nat.pow_le_pow_left (step i (by omega)) _)
    rw [← Nat.pow_mul, Nat.mul_comm, Nat.pow_mul]
    exact Nat.pow_le_pow_left prev _

theorem some_jump (D A : Nat → Nat) (n : Nat)
    (gap : S 0 ^ factors A n < S n ^ factors D n) :
    ∃ i, i < n ∧ S i ^ A i < S (i+1) ^ D i := by
  apply Classical.byContradiction
  intro none
  have h := powers S D A n (fun i hi =>
    Nat.le_of_not_lt fun lt => none ⟨i, hi, lt⟩)
  exact (Nat.not_le.mpr gap) h

/-- Every choice certifying a successor obeys this implication.
    The source may be a different implementation from the optimizer. -/
theorem charge {next src b w t M C : Nat}
    (step : next ≤ src + b*(w^2+w^3) + C*t*M) :
    next - src ≤ b*(w^2+w^3) + C*t*M := by omega

#print axioms additive
#print axioms ratios
#print axioms powers
#print axioms some_jump
#print axioms charge
end Prices
