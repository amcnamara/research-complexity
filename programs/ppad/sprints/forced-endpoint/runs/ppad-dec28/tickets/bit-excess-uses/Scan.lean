import Std

/-! Local control and launch checks for tape.md. A scan consists of fifteen
    links. These equations are for the unshifted active bank. -/
namespace ExcessScan

structure Port where
  x : Bool
  c : Bool
  r : Bool
deriving DecidableEq

-- Records the two operands that the intermediate AND uses. Link 11 only
-- changes c, so reversing link 12 recomputes exactly the same helper.
def forward (v : Port) : Port :=
  let t := v.r ^^ v.c
  let x := v.x ^^ v.c
  let c := v.c ^^ (x && t)
  ⟨x, c, t ^^ c⟩

def backward (v : Port) : Port :=
  let t := v.r ^^ v.c
  let c := v.c ^^ (v.x && t)
  ⟨v.x ^^ c, c, t ^^ c⟩

theorem inverse (v : Port) : backward (forward v) = v := by
  rcases v with ⟨x,c,r⟩
  cases x <;> cases c <;> cases r <;> rfl

theorem idle (x : Bool) : forward ⟨x,false,false⟩ = ⟨x,false,false⟩ := by
  cases x <;> rfl

theorem carry (x : Bool) : forward ⟨x,true,false⟩ = ⟨!x,x,!x⟩ := by
  cases x <;> rfl

theorem returning (x : Bool) : forward ⟨x,false,true⟩ = ⟨x,x,!x⟩ := by
  cases x <;> rfl

structure Entry where
  z : Bool
  r : Bool
  d : Bool
  x : Bool
deriving DecidableEq

-- Across links 1 through 6. The three main bits are the right cell.
def inject (v : Entry) := (v.r ^^ v.z, v.d ^^ v.z, v.x ^^ v.z)
def restore (w : Bool × Bool × Bool) : Entry :=
  let z := w.1 && w.2.1
  ⟨z, w.1 ^^ z, w.2.1 ^^ z, w.2.2 ^^ z⟩

theorem boot :
    inject ⟨true,false,false,false⟩ = (true,true,true) ∧
    restore (true,true,true) = ⟨true,false,false,false⟩ := by decide

theorem cut :
    ∀ r d x, restore (inject ⟨false,r,d,x⟩) = ⟨false,r,d,x⟩ ↔
    (r && d) = false := by decide

-- The sum over all non-final increments of (one plus trailing ones)
-- is (2^n - 1) + (2^(n-1) - 1) + ... + (2 - 1).
def units : Nat → Nat
  | 0 => 0
  | j+1 => units j + (2^(j+1) - 1)

theorem units_eq (n : Nat) : units n + n + 2 = 2^(n+1) := by
  induction n with
  | zero => rfl
  | succ k ih =>
      rw [units, Nat.pow_succ 2 (k+1)]
      omega

theorem scans (n : Nat) :
    1 + n*n + (n+1) * units n + (3*n+1) = (n+1)*2^(n+1) := by
  rw [← units_eq, Nat.mul_add, Nat.mul_add, Nat.add_mul n 1 n, Nat.one_mul]
  omega

#print axioms inverse
#print axioms carry
#print axioms returning
#print axioms idle
#print axioms boot
#print axioms cut
#print axioms scans
end ExcessScan
