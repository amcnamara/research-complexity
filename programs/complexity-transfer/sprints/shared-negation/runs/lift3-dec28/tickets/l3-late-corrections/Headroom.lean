import Mathlib.Data.Nat.Basic
import Mathlib.Tactic

/- Clip the order on one product. Signs outside the selected half
   can only be low negatives, or do not occur at all. -/
namespace Headroom

def code (hi : Bool) (p n : ℕ) :=
  if hi then p - n else min p (n-1)

theorem bounded (hi : Bool) {p n q : ℕ} (hn : 0 < n)
    (hp : p < 2*n) (hq : q ≤ n) :
    code hi p n + q < 2*n := by
  unfold code
  split <;> omega

-- The signed comparison is monotone in the OLD tag, even when the
-- unpopulated half contains formal tags that would give the wrong bit.
def table (hi : Bool) (p y n : ℕ) :=
  if hi then 2*p + y - 2*n else min (2*p+y) (2*n-1)

theorem agrees (hi : Bool) (p y n : ℕ) (hy : y ≤ 1)
    (top : hi = false → p < n) (pos : hi = true → y = 1 → n ≤ p) :
    table hi p y n = 2 * code hi p n + y := by
  cases hi
  · specialize top rfl
    simp only [code, table, Bool.false_eq_true, ↓reduceIte]
    omega
  · specialize pos rfl
    simp only [code, table, ↓reduceIte]
    omega

theorem monoTable (hi : Bool) (p y r z n : ℕ) (h : 2*p+y ≤ 2*r+z) :
    table hi p y n ≤ table hi r z n := by
  unfold table
  split <;> omega

-- The lower estimate u for the unshifted code can discard tail bits.
-- Its uncertainty and the width must fit in the same budget.
theorem flag (p : Prop) [Decidable p] (u a b w d v r e : ℕ)
    (hw : 0 < w) (lo : u ≤ r) (hi : r ≤ u + e)
    (money : w*(b+1+e) ≤ d + w*a)
    (on : p → a ≤ r + v/w)
    (off : ¬ p → r + v/w ≤ b) :
    (w*(b+1) ≤ v + (if p then d else 0) + w*u) ↔ p := by
  classical
  by_cases hp : p
  · have h1 := Nat.mul_le_mul_left w (on hp)
    have h2 := Nat.mul_le_mul_left w hi
    have h3 := Nat.div_mul_le_self v w
    rw [if_pos hp]
    simp only [Nat.mul_add] at money h1 h2
    rw [Nat.mul_comm w (v/w)] at h1
    have h : w*(b+1) ≤ v+d+w*u := by
      simp only [Nat.mul_add]
      omega
    exact iff_of_true h hp
  · have h1 := Nat.mul_le_mul_left w (off hp)
    have h2 := Nat.mul_le_mul_left w lo
    have h3 : v < (v/w+1)*w := (Nat.div_lt_iff_lt_mul hw).mp (by omega)
    rw [if_neg hp]
    simp only [Nat.mul_add, Nat.add_mul, Nat.one_mul, Nat.mul_one] at h1 h3 ⊢
    rw [Nat.mul_comm w (v/w)] at h1
    have h : ¬ w*(b+1) ≤ v+0+w*u := by
      simp only [Nat.mul_add, Nat.mul_one]
      omega
    exact iff_of_false h hp

#print axioms bounded
#print axioms agrees
#print axioms monoTable
#print axioms flag
end Headroom
