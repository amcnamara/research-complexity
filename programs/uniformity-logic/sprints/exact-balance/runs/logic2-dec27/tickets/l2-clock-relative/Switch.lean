import Std

/-! Local arithmetic for the high-row switch. Carries use 0 through 3.
    R is a prefix deficit and s is a prefix deviation from triples. -/
namespace HighRow

theorem cutPair (b R s : Int) :
    (0 ≤ b+2*s+R ∧ b+2*s+R ≤ 3) ↔
    (s = -((b+R)/2) ∨ s = -((b+R)/2) + 1) := by omega

theorem peak (b R : Int)
    (h : (b+R)/2 - b/2 ≤ 1) : R ≤ 3 := by omega

theorem triggered (b R s : Int) (hb : 0 ≤ b) (hs : 0 ≤ s)
    (h : b+2*s+R ≤ 3) : (b+R)/2 - b/2 ≤ 1 := by omega

theorem expand (r g s : Int)
    (hx : s = r ∨ s = r+1) (ha : 0 ≤ g-s ∧ g-s ≤ 3) :
    (0 ≤ g-(r-1) ∧ g-(r-1) ≤ 3) ∨
    (0 ≤ g-(r+2) ∧ g-(r+2) ≤ 3) := by omega

theorem lowCarry (c a b e f : Int)
    (hor : 0 ≤ a ∧ a ≤ 3 ∧ 0 ≤ b ∧ b ≤ 3)
    (hc : 0 ≤ c-a-3*e ∧ c-a-3*e ≤ 3)
    (hd : 0 ≤ c-b-3*f ∧ c-b-3*f ≤ 3) : e-f ≤ 2 := by omega

theorem adjacent (r s x y : Int) (drop : r-1 ≤ s ∧ s ≤ r)
    (bounds : (r ≤ x ∧ x ≤ r+1 ∧ s ≤ y ∧ y ≤ s+1) ∨
              (r = s ∧ r-1 ≤ x ∧ x ≤ r+1 ∧ r-1 ≤ y ∧ y ≤ r+1) ∨
              (r = s ∧ r ≤ x ∧ x ≤ r+2 ∧ r ≤ y ∧ y ≤ r+2)) :
    1 ≤ 3+y-x ∧ 3+y-x ≤ 6 := by omega

-- Multiply both expanded family sizes. Each unfixed position has a gain.
structure Slot where
  base : Nat
  lo : Nat
  hi : Nat
  size : 1 ≤ base ∧ base ≤ 2
  keep : base ≤ lo ∧ base ≤ hi
  extra : base < lo ∨ base < hi

theorem gain (x : Slot) : 3*(x.base*x.base) ≤ 2*(x.lo*x.hi) := by
  have size := x.size
  have keep := x.keep
  have lt := x.extra
  have inc : x.base*(x.base+1) ≤ x.lo*x.hi := by
    rcases lt with a | a
    · rw [Nat.mul_comm x.base]
      exact Nat.mul_le_mul (by omega) keep.2
    · exact Nat.mul_le_mul keep.1 (by omega)
  have which : x.base = 1 ∨ x.base = 2 := by omega
  rcases which with e | e <;> rw [e] at inc ⊢ <;> omega

def mass (p : Slot → Nat) : List Slot → Nat
  | [] => 1
  | x :: xs => p x * mass p xs

theorem product (xs : List Slot) :
    3^xs.length * (mass Slot.base xs * mass Slot.base xs) ≤
    2^xs.length * (mass Slot.lo xs * mass Slot.hi xs) := by
  induction xs with
  | nil => decide
  | cons x xs ih =>
    simp only [List.length_cons, Nat.pow_succ, mass]
    calc
      _ = 3*(x.base*x.base) * (3^xs.length * (mass Slot.base xs * mass Slot.base xs)) := by ac_rfl
      _ ≤ 2*(x.lo*x.hi) * (2^xs.length * (mass Slot.lo xs * mass Slot.hi xs)) :=
        Nat.mul_le_mul (gain x) ih
      _ = _ := by ac_rfl

#print axioms cutPair
#print axioms peak
#print axioms triggered
#print axioms expand
#print axioms lowCarry
#print axioms adjacent
#print axioms product
end HighRow
