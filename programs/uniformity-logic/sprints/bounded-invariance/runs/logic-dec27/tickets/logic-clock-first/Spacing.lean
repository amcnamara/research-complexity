import Std

namespace FirstClock

/-- At source index i pick a length j with b useful bits. -/
structure Slot (i : Nat) where
  j : Nat
  b : Nat
  pos : 2 ≤ b
  fit : b ≤ j
  room : i + 1 < 2^(b/2)

namespace Slot
variable {i k : Nat}

def step (x : Slot i) : Nat := 2^(x.j-1-x.b/2)

def time (x : Slot i) : Nat :=
  2^(x.j-1) + (i+1)*x.step - 1

theorem positive (x : Slot i) : 0 < x.step := Nat.pow_pos (by decide)

theorem numeral (x : Slot i) :
    x.time + 1 = 2^(x.j-1) + (i+1)*x.step := by
  have : 0 < 2^(x.j-1) := Nat.pow_pos (by decide)
  unfold time
  omega

theorem length (x : Slot i) :
    2^(x.j-1) ≤ x.time + 1 ∧ x.time + 1 < 2^x.j := by
  have h := x.pos
  have g := x.fit
  have span : 2^(x.b/2) * x.step = 2^(x.j-1) := by
    unfold step
    rw [← Nat.pow_add]
    congr 1; omega
  have full : 2^x.j = 2^(x.j-1) * 2 := by
    conv => lhs; arg 2; rw [show x.j = x.j-1+1 by omega]
    rw [Nat.pow_succ]
  have m := Nat.mul_lt_mul_of_pos_right x.room x.positive
  rw [span] at m
  rw [x.numeral, full]
  omega

theorem spacing (x : Slot i) (y : Slot k) (lt : i < k)
    (ordered : x.j ≤ y.j) (consistent : x.j = y.j → x.b = y.b) :
    x.time + y.step ≤ y.time := by
  by_cases e : x.j = y.j
  · have s : x.step = y.step := by
      unfold step
      rw [e, consistent e]
    have ax := x.numeral
    rw [e, s] at ax
    have ay := y.numeral
    have p := Nat.mul_le_mul_right y.step (show i+1+1 ≤ k+1 by omega)
    rw [Nat.succ_mul] at p
    omega
  · have h := Nat.pow_le_pow_right (n := 2) (by decide)
      (show x.j ≤ y.j-1 by omega)
    have hx := x.length.2
    have hy := y.numeral
    rw [Nat.succ_mul] at hy
    omega

theorem precision (x : Slot i) : (x.time + 1) / 2^x.b < x.step := by
  have h := x.pos
  have g := x.fit
  have p : 2^x.j ≤ x.step * 2^x.b := by
    unfold step
    rw [← Nat.pow_add]
    exact Nat.pow_le_pow_right (by decide) (by omega)
  have lim := x.length.2
  apply Classical.byContradiction
  intro hn
  have lo := Nat.mul_le_mul_right (2^x.b)
    (show x.step ≤ (x.time+1)/2^x.b by omega)
  have hi := Nat.div_mul_le_self (x.time+1) (2^x.b)
  omega

/-- Uniform first-hit recovery from a slot function even if the first
    positive translated bound is strictly below the retimed hit. -/
theorem recover (slot : (n : Nat) → Slot n)
    (ordered : ∀ i k, i < k → (slot i).j ≤ (slot k).j)
    (consistent : ∀ i k, (slot i).j = (slot k).j → (slot i).b = (slot k).b)
    (t q : Nat) (upper : q ≤ (slot t).time)
    (lower : (slot t).time - q ≤ ((slot t).time+1)/2^(slot t).b) (n : Nat) :
    q ≤ (slot n).time ↔ t ≤ n := by
  constructor
  · intro hit
    apply Classical.byContradiction
    intro hn
    have h : n < t := by omega
    have s := spacing (slot n) (slot t) h (ordered n t h) (consistent n t)
    have p := precision (slot t)
    omega
  · intro le
    by_cases h : t = n
    · exact h ▸ upper
    · have nt : t < n := by omega
      have s := spacing (slot t) (slot n) nt (ordered t n nt) (consistent t n)
      omega

end Slot

/-- The precision loss after retaining the leading useful bits plus one. -/
theorem rounding (t q h l : Nat) (same : q ≤ t)
    (lo : 2^(l-1) ≤ t+1) (mantissa : 2^(l-1) ≤ q+1)
    (hd : h ≤ l-1) (tail : t-q < 2^(l-1-h)) :
    (t-q)*2^h ≤ t+1 ∧ q ≤ t ∧ 2^(l-1) ≤ q+1 := by
  have loss := Nat.mul_le_mul_right (2^h) (Nat.le_of_lt tail)
  rw [← Nat.pow_add, Nat.sub_add_cancel hd] at loss
  exact ⟨Nat.le_trans loss lo, same, mantissa⟩

#print axioms Slot.length
#print axioms Slot.spacing
#print axioms Slot.precision
#print axioms Slot.recover
#print axioms rounding
end FirstClock
