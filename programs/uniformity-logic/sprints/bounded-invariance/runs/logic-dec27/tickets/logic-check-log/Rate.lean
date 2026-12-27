import Std

/- Exact rational accounting for an attempted history row. a/d is the
   promised coefficient, b the payload width, r the extra digit width.
   The proof takes only the already consumed prefix as credit. -/
namespace DelayRate

def up (x y : Nat) := (x+y-1)/y

theorem ceil_spec (x : Nat) {y : Nat} (h : 0 < y) :
    x ≤ y * up x y ∧ y * up x y < x + y := by
  have := Nat.div_add_mod (x+y-1) y
  have := Nat.mod_lt (x+y-1) h
  unfold up
  omega

-- This choice of r works for any numerator strictly above its denominator.
theorem choose {a d : Nat} (b : Nat) (ha : d < a) :
    d * (b + (d*b+1)) < a * (d*b+1) := by
  have h := Nat.mul_le_mul_right (d*b+1) (show d+1 ≤ a by omega)
  rw [Nat.add_mul, Nat.one_mul] at h
  rw [Nat.mul_add]
  omega

def width (a d s r : Nat) := up (2 * (a*r)) (a*r - d*s)
def exponent (a d s r : Nat) := up (d*s * width a d s r) a

def credit (a d s r w : Nat) :=
  if w ≤ width a d s r then exponent a d s r else r * (w-2)

theorem bill {a d s r : Nat} (ha : 0 < a) (rate : d*s < a*r) (w : Nat) :
    d*s*w ≤ a * credit a d s r w := by
  unfold credit
  split
  · rename_i small
    exact Nat.le_trans (Nat.mul_le_mul_left _ small) (ceil_spec _ ha).1
  · rename_i large
    have cover : 2 * (a*r) ≤ (a*r - d*s) * w :=
      Nat.le_trans (ceil_spec (2 * (a*r)) (by omega : 0 < a*r - d*s)).1
        (Nat.mul_le_mul_left _ (Nat.le_of_not_ge large))
    rw [Nat.sub_mul] at cover
    rw [← Nat.mul_assoc, Nat.mul_sub, Nat.mul_two]
    omega

/-- During the initial prefix separation is zero. Afterward, the
    schedule must bound the current gap and supply the indicated
    bits from the header or the previous completed group. -/
theorem all_stops {a d s r w g m : Nat} (ha : 0 < a) (rate : d*s < a*r)
    (localGap : g ≤ s*w) (paid : 2 ^ credit a d s r w ≤ m) :
    2 ^ (d*g) ≤ (m+2)^a ∧ d*g ≤ a*((m+1).log2+1) := by
  have charge : d*g ≤ a * credit a d s r w := by
    apply Nat.le_trans (Nat.mul_le_mul_left d localGap)
    rw [← Nat.mul_assoc]
    exact bill ha rate w
  constructor
  · calc
      2 ^ (d*g) ≤ 2 ^ (a * credit a d s r w) :=
        Nat.pow_le_pow_right (by decide) charge
      _ = (2 ^ credit a d s r w)^a := by rw [Nat.mul_comm a, Nat.pow_mul]
      _ ≤ (m+2)^a := Nat.pow_le_pow_left (by omega) _
  · have e : credit a d s r w ≤ (m+1).log2 :=
      (Nat.le_log2 (by omega : m+1 ≠ 0)).mpr (by omega)
    exact Nat.le_trans charge (Nat.mul_le_mul_left a (by omega))

-- The checked case can use a suffix after a verified prefix.
theorem suffix {peak pre extra : Nat} (h : 2^peak ≤ extra) :
    peak ≤ (pre+extra+1).log2 + 1 := by
  have e : peak ≤ (pre+extra+1).log2 :=
    (Nat.le_log2 (by omega : pre+extra+1 ≠ 0)).mpr (by omega)
  omega

#print axioms ceil_spec
#print axioms choose
#print axioms all_stops
#print axioms suffix

end DelayRate
