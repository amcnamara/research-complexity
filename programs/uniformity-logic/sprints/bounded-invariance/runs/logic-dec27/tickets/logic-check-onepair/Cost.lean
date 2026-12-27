import Std

/-! A numerical check independent of the physical implementation.
Use bit positions consumed by the leader after leaving the left marker.
n counts visited rows, i the internal ones. -/
namespace WidthCost

def cost (d n i : Nat) := 2*d * (66*n+i-1)

theorem widthCost (d n i : Nat) (nonempty : 0 < n) (sub : i ≤ n)
    (many : 2^d ≤ 128*(d-5)*i) (few : d*n ≤ 2*2^d) :
    2^d ≤ cost d n i ∧ cost d n i ≤ 268*2^d := by
  unfold cost
  constructor
  · apply Nat.le_trans many
    have low : 128*(d-5)*i = 2*(d-5)*(64*i) := by
      rw [Nat.mul_assoc 2, Nat.mul_left_comm (d-5) 64 i, ← Nat.mul_assoc 2 64, Nat.mul_assoc 128]
    rw [low]
    exact Nat.mul_le_mul (by omega) (by omega)
  · calc
      _ ≤ 2*d * (67*n) := Nat.mul_le_mul_left _ (by omega)
      _ = 134 * (d*n) := by
        rw [Nat.mul_assoc, Nat.mul_left_comm d 67 n, ← Nat.mul_assoc]
      _ ≤ 268 * 2^d := by omega

def cap (m : Nat) := (m+1).log2+1

theorem ceiling (m b : Nat) : cap m ≤ b ↔ m+2 ≤ 2^b := by
  unfold cap
  have h := Nat.log2_lt (n := m+1) (k := b) (by omega)
  omega

/-- L is the first-hit length of the continuing clock, or any schedule
with the same initial and per-width bounds. -/
structure Schedule (L : Nat → Nat) : Prop where
  init : L 6 = 70
  low : ∀ d, 6 ≤ d → L d + 2^d + 1 ≤ L (d+1)
  high : ∀ d, 6 ≤ d → L (d+1) ≤ L d + 268 * 2^d + 1

variable {L : Nat → Nat}

theorem upper (h : Schedule L) (d : Nat) (hd : 6 ≤ d) :
    L d ≤ 269 * 2^d := by
  induction d with
  | zero => omega
  | succ d ih =>
    by_cases h6 : d = 5
    · subst d
      rw [h.init]
      decide
    have h7 : 6 ≤ d := by omega
    have hi := h.high d h7
    have hi' := ih h7
    have hp := Nat.pow_pos (by decide : 0 < 2) (n := d)
    rw [Nat.pow_succ]
    omega

theorem charge (h : Schedule L) (d m : Nat) (hd : 6 ≤ d) (hit : L d ≤ m) :
    d ≤ cap m := by
  cases d with
  | zero => omega
  | succ d =>
    unfold cap
    apply Nat.succ_le_succ
    rw [Nat.le_log2 (by omega)]
    by_cases h6 : d = 5
    · subst d
      rw [h.init] at hit
      omega
    have := h.low d (by omega)
    omega

theorem tight (h : Schedule L) (d m : Nat) (hd : 6 ≤ d)
    (hit : L d ≤ m) (miss : m < L (d+1)) : d ≤ cap m ∧ cap m ≤ d+10 := by
  refine ⟨charge h d m hd hit, (ceiling _ _).mpr ?_⟩
  have hi := upper h (d+1) (by omega)
  have hp := Nat.pow_pos (by decide : 0 < 2) (n := d)
  rw [Nat.pow_succ] at hi
  rw [Nat.pow_add]
  omega

theorem short (m : Nat) (h : m < 70) : cap m ≤ 7 := by
  rw [ceiling]
  omega

#print axioms widthCost
#print axioms ceiling
#print axioms tight
#print axioms short
end WidthCost
