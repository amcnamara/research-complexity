import Std

namespace VariableProjection.Freeze

-- At deletion from j fields r j variables disappear from the union.
def total (r : Nat → Nat) : Nat → Nat
  | 0 => 0
  | j+1 => total r j + r (j+1)

def Budget (B : Nat) (r : Nat → Nat) :=
  ∀ j, 0 < j → j * 2 ^ r j ≤ B

def excess (r : Nat → Nat) (s : Nat) (j : Nat) := r j - s

-- The thresholds for the remaining layers are divided by two each time.
theorem scale {B : Nat} {r : Nat → Nat} (h : Budget B r)
    (s j : Nat) (pos : 0 < j) (live : 0 < excess r s j) :
    j * 2 ^ excess r s j ≤ B / 2 ^ s := by
  have le : s ≤ r j := by unfold excess at live; omega
  rw [Nat.le_div_iff_mul_le (by exact Nat.two_pow_pos s), Nat.mul_assoc,
    ← Nat.pow_add, show excess r s j + s = r j by exact Nat.sub_add_cancel le]
  exact h j pos

def Layers (B : Nat) (r : Nat → Nat) :=
  ∀ j, 0 < j → 0 < r j → j * 2 ^ r j ≤ B

-- Halving induction from the earlier name budget, here with a non-strict cost.
theorem sum_bound {r : Nat → Nat} (B : Nat) (h : Layers B r) (j : Nat) :
    total r j ≤ B := by
  induction B using Nat.strongRecOn generalizing r with
  | ind B ih =>
    have short : Layers (B/2) (excess r 1) := by
      intro i pos live
      unfold excess at *
      have w := h i pos (by omega)
      rw [Nat.le_div_iff_mul_le (by decide : 0 < 2), Nat.mul_assoc, ← Nat.pow_succ,
        show (r i - 1).succ = r i by omega]
      exact w
    have split (k : Nat) : total r k ≤ min k (B/2) + total (excess r 1) k := by
      induction k with
      | zero => simp [total]
      | succ k step =>
        have atK : excess r 1 (k+1) = r (k+1) - 1 := rfl
        rw [total, total]
        by_cases on : 0 < r (k+1)
        · have cap : (k+1)*2 ≤ B := by
            apply Nat.le_trans _ (h _ (by omega) on)
            have lo := Nat.one_le_two_pow (n := r (k+1)-1)
            rw [show r (k+1) = (r (k+1)-1).succ by omega, Nat.pow_succ]
            exact Nat.mul_le_mul_left _ (by omega)
          omega
        · omega
    have w := split j
    by_cases nonzero : 0 < B
    · have next := ih (B/2) (by omega) short
      omega
    · have off (i : Nat) (pos : 0 < i) : r i = 0 := by
        by_cases ne : r i = 0
        · exact ne
        have b := h i pos (by omega)
        have lb := Nat.mul_le_mul_left i (Nat.one_le_two_pow (n := r i))
        rw [Nat.mul_one] at lb
        omega
      clear w ih
      induction j with
      | zero => simp [total]
      | succ i prev => rw [total, off _ (by omega), Nat.add_zero]; exact prev

theorem union_bound {r : Nat → Nat} {B : Nat} (h : Budget B r) (s j : Nat) :
    total r j ≤ j*s + B / 2 ^ s := by
  have tail := sum_bound (r := excess r s) (B/2^s) (scale h s) j
  have truncate (k : Nat) : total r k ≤ k*s + total (excess r s) k := by
    induction k with
    | zero => simp [total]
    | succ k step =>
      have atK : excess r s (k+1) = r (k+1) - s := rfl
      rw [total, Nat.succ_mul, total]
      omega
  have w := truncate j
  omega

-- The order of selecting fields and the order of deleting them can differ.
theorem frozen {g r : Nat → Nat} {B : Nat} (h : Budget B r)
    (s j : Nat) (fresh : ∀ i, 0 < i → i ≤ j → 2*s ≤ g i)
    (same : total g j = total r j) :
    total g j ≤ 2 * (B / 2 ^ s) := by
  have lower (k : Nat) (le : k ≤ j) : 2 * (k*s) ≤ total g k := by
    induction k with
    | zero => simp [total]
    | succ i step =>
      have u := step (by omega)
      have v := fresh (i+1) (by omega) le
      rw [Nat.succ_mul i s, total]
      omega
  have w := union_bound h s j
  have t := lower j (Nat.le_refl _)
  omega

#print axioms scale
#print axioms sum_bound
#print axioms union_bound
#print axioms frozen
end VariableProjection.Freeze
