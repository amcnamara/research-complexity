import Std

namespace Placement

/- Full-adder records. -/
def bit (a : Bool) : Nat := a.toNat
def lower (a b c : Bool) := xor (xor a b) c
def carry (a b c : Bool) := (a && b) || (a && c) || (b && c)

theorem full (a b c : Bool) :
    bit a + bit b + bit c = bit (lower a b c) + 2 * bit (carry a b c) := by
  cases a <;> cases b <;> cases c <;> decide

def adders : Nat → Nat
  | 0 => 0
  | n+1 => 2*adders n+(n+1)

theorem size (n : Nat) : adders n + n + 2 = 2*2^n := by
  induction n with
  | zero => decide
  | succ n ih => rw [adders, Nat.pow_succ]; omega

theorem fits (u t h l cnt : Nat) (u2 : 2 ≤ u) (cap : cnt < 4*u)
    (positive : 1 ≤ l) (vertices : t ≤ (u+1)*(2*l)+2*u+8*cnt)
    (host : 80*l*u ≤ h) : 2*t ≤ h := by
  have x := Nat.mul_le_mul_left l u2
  have y := Nat.mul_le_mul_right u positive
  rw [Nat.add_mul, Nat.one_mul, Nat.mul_left_comm, Nat.mul_comm u l] at vertices
  rw [Nat.mul_assoc] at host
  omega

/- Left and right records need agree on the membership bit. Each selected
   left-right pair reads the single flag of its active cell. -/
def admits (n : Nat) (bitAt : Fin n → Prop) (edge : Fin n → Fin n → Prop) : Prop :=
  ∀ i k, i < k → bitAt i → bitAt k → edge i k

theorem flags {n : Nat} {A B : Type} (a : A) (b : B)
    (x y : Fin n → Prop) (row : Fin n → A) (col : Fin n → B)
    (same : ∀ i, x i ↔ y i) (lr : ∀ i, x i → row i = a)
    (rc : ∀ i, y i → col i = b)
    (edge : A → B → Fin n → Fin n → Prop) :
    (∀ i k, i < k → x i → y k → edge (row i) (col k) i k)
    ↔ admits n x (edge a b) := by
  constructor
  · intro h i k lt xi xk
    have yk := (same k).mp xk
    simpa only [lr i xi, rc k yk] using h i k lt xi yk
  · intro h i k lt xi yk
    rw [lr i xi, rc k yk]
    exact h i k lt xi ((same k).mpr yk)

#print axioms full
#print axioms size
#print axioms fits
#print axioms flags
end Placement
