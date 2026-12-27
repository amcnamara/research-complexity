import Std

/-!
One signal moves a head by one cell. At the far delimiter the next signal
reverses without moving and relays immediately. Phase is distance already
travelled in the current direction. Pulses are counted from the end of setup.
-/
namespace Prescribed

def advance (j : Nat) (s : Nat × Nat) : Nat × Nat :=
  if s.1 = j+1 then (0, s.2+1) else (s.1+1, s.2)

def stage (j : Nat) : Nat → Nat × Nat
  | 0 => (0, 0)
  | n+1 => advance j (stage j n)

theorem accounting (j n : Nat) :
    (stage j n).1 < j+2 ∧ (stage j n).2 * (j+2) + (stage j n).1 = n := by
  induction n with
  | zero => simp [stage]
  | succ n ih =>
    rw [stage, advance]
    split
    · simp only [Nat.add_mul, Nat.one_mul]
      omega
    · simp only
      omega

theorem pulses (j n : Nat) : (stage j n).2 = n / (j+2) := by
  have h := accounting j n
  symm
  apply Nat.div_eq_of_lt_le
  · omega
  · rw [Nat.add_mul, Nat.one_mul]
    omega

-- Each stage consumes every incoming pulse in the very same transition.
def chain (j n : Nat) : Nat → Nat
  | 0 => n
  | d+1 => (stage j (chain j n d)).2

theorem count (j n d : Nat) : chain j n d = n / (j+2)^d := by
  induction d with
  | zero => simp [chain]
  | succ d ih =>
    rw [chain, pulses, ih, Nat.div_div_eq_div_mul, Nat.pow_succ]

theorem first (j d : Nat) :
    (∀ n < (j+2)^d, chain j n d = 0) ∧ chain j ((j+2)^d) d = 1 := by
  constructor
  · intro n h
    rw [count, Nat.div_eq_of_lt h]
  · rw [count, Nat.div_self (Nat.pow_pos (by omega))]

def stop (d j : Nat) := 2*j + 3 + (j+2)^d
def size (c d j : Nat) := 2*c * (stop d j + 1)^2

theorem strict (c d i j : Nat) (hc : 0 < c) (h : i < j) :
    size c d i < size c d j := by
  have e := Nat.pow_le_pow_left (show i+2 ≤ j+2 by omega) d
  have a : stop d i + 1 < stop d j + 1 := by unfold stop; omega
  exact Nat.mul_lt_mul_of_pos_left (Nat.pow_lt_pow_left a (by decide)) (by omega)

theorem exact (c d : Nat) (hc : 0 < c) (accept : Nat → Prop)
    (j : Nat) (hj : 0 < j) :
    (∃ i, 0 < i ∧ accept i ∧ size c d i = size c d j) ↔ accept j := by
  constructor
  · rintro ⟨i, _, good, eq⟩
    rcases Nat.lt_trichotomy i j with lt | same | gt
    · exact False.elim ((Nat.ne_of_lt (strict c d i j hc lt)) eq)
    · exact same ▸ good
    · exact False.elim ((Nat.ne_of_lt (strict c d j i hc gt)) eq.symm)
  · exact fun good => ⟨j, hj, good, rfl⟩

#print axioms accounting
#print axioms first
#print axioms strict
#print axioms exact
end Prescribed
