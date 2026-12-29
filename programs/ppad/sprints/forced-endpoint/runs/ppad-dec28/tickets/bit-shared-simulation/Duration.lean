import Std

/-!
Path lengths in the two-mark simulation. The layer recurrence is assumed
for the actual job tree, indexed by physical distance and exceptional count.
We work with an integer factor to avoid division or rounding.
-/
namespace SharedDuration

theorem marked {z u v f : Nat} (large : 2 ≤ f) (order : u ≤ v)
    (pack : u + v ≤ z) :
    f * u ≤ (f - 1) * z ∧ (z ≤ f * u → f * v ≤ (f - 1) * z) := by
  have total : f*u + f*v ≤ f*z := by
    rw [← Nat.mul_add]
    exact Nat.mul_le_mul_left _ pack
  have saved : f * z = (f-1) * z + z := by
    rw [← Nat.succ_mul]
    congr 1
    omega
  have light : f*u ≤ f*v := Nat.mul_le_mul_left _ order
  have two : 2*z ≤ f*z := Nat.mul_le_mul_right _ large
  omega

/-- Binomial coefficients by rows of Pascal's triangle. -/
def choose : Nat → Nat → Nat
  | 0, 0 => 1
  | 0, _+1 => 0
  | _+1, 0 => 1
  | d+1, i+1 => choose d (i+1) + choose d i

structure Flow (f z : Nat) where
  mass : Nat → Nat → Nat
  root : mass 0 0 ≤ z
  empty : ∀ i, mass 0 (i+1) = 0
  ordinary : ∀ d, mass (d+1) 0 ≤ mass d 0
  step : ∀ d i, f * mass (d+1) (i+1) ≤ f * mass d (i+1) + mass d i

variable {f z : Nat} (w : Flow f z)

theorem layer (d i : Nat) : f^i * w.mass d i ≤ z * choose d i := by
  induction d generalizing i with
  | zero =>
    cases i with
    | zero => simpa [choose] using w.root
    | succ i => simp [choose, w.empty]
  | succ d ih =>
    cases i with
    | zero =>
      have eq : choose d 0 = 1 := by cases d <;> rfl
      simpa [choose, eq] using Nat.le_trans (w.ordinary d) (by simpa using ih 0 :
        w.mass d 0 ≤ z * choose d 0)
    | succ i =>
      calc
        _ = f^i * (f * w.mass (d+1) (i+1)) := by rw [Nat.pow_succ, Nat.mul_assoc]
        _ ≤ f^i * (f * w.mass d (i+1) + w.mass d i) :=
          Nat.mul_le_mul_left _ (w.step d i)
        _ = f^(i+1) * w.mass d (i+1) + f^i * w.mass d i := by
          rw [Nat.mul_add, Nat.pow_succ, Nat.mul_assoc]
        _ ≤ z * choose d (i+1) + z * choose d i := Nat.add_le_add (ih (i+1)) (ih i)
        _ = _ := by rw [choose, Nat.mul_add]

def total (g : Nat → Nat) : Nat → Nat
  | 0 => 0
  | d+1 => total g d + g d

/-- Sum the job counts in a fixed column over distances strictly below D. -/
theorem visits {m : Nat} (jobs : Nat → Nat → Nat)
    (minimum : ∀ d i, m * jobs d i ≤ w.mass d i) (D i : Nat) :
    f^i * m * total (fun d => jobs d i) D ≤ z * choose D (i+1) := by
  induction D with
  | zero => simp [choose, total]
  | succ D ih =>
    have here : f^i * m * jobs D i ≤ z * choose D i := by
      rw [Nat.mul_assoc]
      exact Nat.le_trans (Nat.mul_le_mul_left _ (minimum D i)) (layer w D i)
    rw [total, Nat.mul_add, choose, Nat.mul_add]
    exact Nat.add_le_add ih here

#print axioms marked
#print axioms layer
#print axioms visits

end SharedDuration
