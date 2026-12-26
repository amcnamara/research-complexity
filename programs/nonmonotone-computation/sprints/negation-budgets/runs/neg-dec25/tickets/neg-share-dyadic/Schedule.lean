import Std

/-!
A row is numbered in reverse, so row r corresponds to residue H-1-r.
The number of visits to this residue before t is (t+r)/H. A window
of length at most H encodes a bit by the change in this quotient.
All sums use the half-open interval starting at zero.
-/

namespace Schedule

def total (f : Nat → Nat) : Nat → Nat
  | 0 => 0
  | k+1 => total f k + f k

def window (H t d r : Nat) : Nat := (t+d+r)/H - (t+r)/H

theorem mono {H x y : Nat} (pos : 0 < H) (le : x ≤ y) : x/H ≤ y/H :=
  (Nat.le_div_iff_mul_le pos).mpr (Nat.le_trans (Nat.div_mul_le_self x H) le)

theorem isBit {H d : Nat} (pos : 0 < H) (fit : d ≤ H) (t r : Nat) :
    window H t d r ≤ 1 := by
  have a : (t+d+r)/H ≤ (t+r+H)/H := mono pos (by omega)
  rw [Nat.add_div_right _ pos] at a
  unfold window
  omega

theorem base {H : Nat} (pos : 0 < H) (t : Nat) :
    total (fun r => (t+r)/H) H = t := by
  induction t with
  | zero =>
    have empty (i : Nat) (hi : i ≤ H) : total (fun r => (0+r)/H) i = 0 := by
      induction i with
      | zero => rfl
      | succ i ih =>
        rw [total, ih (by omega), Nat.div_eq_of_lt (by omega), Nat.add_zero]
    exact empty H (Nat.le_refl H)
  | succ t ih =>
    have slide (i : Nat) :
        total (fun r => (t+1+r)/H) i + t/H =
          total (fun r => (t+r)/H) i + (t+i)/H := by
      induction i with
      | zero => simp [total]
      | succ i prev =>
        rw [total, total, show t+1+i = t+(i+1) by omega]
        omega
    have eq := slide H
    rw [ih, Nat.add_div_right _ pos] at eq
    omega

/-- The count of rows labelled one is exactly the length of the window. -/
theorem count {H : Nat} (pos : 0 < H) (t d : Nat) :
    total (window H t d) H = d := by
  have delta (i : Nat) :
      total (window H t d) i + total (fun r => (t+r)/H) i =
        total (fun r => (t+d+r)/H) i := by
    induction i with
    | zero => rfl
    | succ i ih =>
      rw [total, total, total]
      unfold window at *
      have le : (t+i)/H ≤ (t+d+i)/H := mono pos (by omega)
      omega
  have eq := delta H
  rw [base pos, base pos] at eq
  omega

def even (H e w r j : Nat) := window H (j*w) e r
def odd (H e w r j : Nat) := window H (j*w) (e+w) r

theorem votes {H : Nat} (pos : 0 < H) (e w j : Nat) :
    total (fun r => even H e w r j) H = e ∧
    total (fun r => odd H e w r j) H = e+w :=
  ⟨count pos _ _, count pos _ _⟩

theorem upward {H : Nat} (pos : 0 < H) (e w r j : Nat) :
    even H e w r j ≤ odd H e w r j := by
  unfold even odd window
  have le : (j*w+e+r)/H ≤ (j*w+(e+w)+r)/H := mono pos (by omega)
  omega

theorem downward {H : Nat} (pos : 0 < H) (e w r j : Nat) :
    odd H e w r j - even H e w r (j+1) =
      ((j+1)*w+r)/H - (j*w+r)/H := by
  unfold even odd window
  rw [Nat.succ_mul, show j*w+(e+w)+r = j*w+w+e+r by omega]
  have lo : (j*w+r)/H ≤ (j*w+w+r)/H := mono pos (by omega)
  have hi : (j*w+w+r)/H ≤ (j*w+w+e+r)/H := mono pos (by omega)
  omega

/-- A fall between bits counts as one, all other transitions as zero. -/
def falls (H e w r a : Nat) :=
  total (fun j => odd H e w r j - even H e w r (j+1)) a

theorem sweep {H r : Nat} (hr : r < H) (e w a : Nat) :
    falls H e w r a = (a*w+r)/H := by
  have pos : 0 < H := by omega
  unfold falls
  induction a with
  | zero => simp [total, Nat.div_eq_of_lt hr]
  | succ a ih =>
    rw [total, ih, downward pos]
    have le : (a*w+r)/H ≤ ((a+1)*w+r)/H := mono pos (by rw [Nat.succ_mul]; omega)
    omega

theorem budget {H r a w b : Nat} (hr : r < H) (cap : a*w ≤ H*b) (e : Nat) :
    falls H e w r a ≤ b := by
  rw [sweep hr]
  apply Nat.le_of_lt_succ
  apply (Nat.div_lt_iff_lt_mul (by omega : 0 < H)).mpr
  rw [Nat.succ_mul, Nat.mul_comm b H]
  omega

#print axioms isBit
#print axioms votes
#print axioms upward
#print axioms downward
#print axioms sweep
#print axioms budget
end Schedule
