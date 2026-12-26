import Std

/-!
A subset expansion after clearing denominators. For a chosen set of
coordinates only the intersection size with a witness is relevant.
F is its multiplier indexed by this size.
-/
namespace Scalar.Density

def diff (f : Nat → Int) (i : Nat) := f (i+1) - f i

def coef (f : Nat → Int) : Nat → Int
  | 0 => f 0
  | n+1 => coef (diff f) n

/-- Sum g on subset sizes of an n-element set, counting multiplicities. -/
def powerSum (g : Nat → Int) : Nat → Int
  | 0 => g 0
  | n+1 => powerSum g n + powerSum (fun i => g (i+1)) n

theorem expansion (f : Nat → Int) (n : Nat) : powerSum (coef f) n = f n := by
  induction n generalizing f with
  | zero => rfl
  | succ n ih =>
    change powerSum (coef f) n + powerSum (coef (diff f)) n = _
    rw [ih,ih,diff]
    omega

/-- If f grows in absolute value at most as B * R^i, the coefficients
are bounded in absolute value by B * (R+1)^j. -/
theorem growth (f : Nat → Int) (B R n : Nat)
    (bound : ∀ i ≤ n, (f i).natAbs ≤ B*R^i) :
    (coef f n).natAbs ≤ B*(R+1)^n := by
  induction n generalizing B f with
  | zero => simpa [coef] using bound 0 (Nat.le_refl _)
  | succ n ih =>
    rw [coef, Nat.pow_succ, Nat.mul_comm ((R+1)^n), ← Nat.mul_assoc]
    apply ih
    intro i hi
    calc
      _ ≤ (f (i+1)).natAbs + (f i).natAbs := Int.natAbs_sub_le _ _
      _ ≤ B*R^(i+1) + B*R^i :=
        Nat.add_le_add (bound _ (by omega)) (bound _ (by omega))
      _ = B*(R+1)*R^i := by
        rw [Nat.pow_succ, Nat.mul_add, Nat.mul_one, Nat.add_mul]
        congr 1
        ac_rfl

#print axioms expansion
#print axioms growth
end Scalar.Density
