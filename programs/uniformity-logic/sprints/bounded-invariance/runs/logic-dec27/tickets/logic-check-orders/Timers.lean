import Std

/-! Exact firing time of the ripple of parallel tape signals.
A local signal moves one cell toward the far delimiter. At that delimiter
it stays, emits, and flips direction. Position is distance from the last
delimiter of departure, so it becomes zero on the emitting signal. -/
namespace UnaryTiming

def scan (j : Nat) : Nat → Nat × Nat
  | 0 => (0,0)
  | t+1 =>
    let (out, pos) := scan j t
    if pos = j+1 then (out+1,0) else (out,pos+1)

theorem signals (j t : Nat) : (scan j t).1 = t / (j+2) := by
  have inv (n : Nat) :
      (scan j n).1 * (j+2) + (scan j n).2 = n ∧ (scan j n).2 < j+2 := by
    induction n with
    | zero => simp [scan]
    | succ n ih =>
      rw [scan]
      generalize scan j n = s at *
      obtain ⟨out,pos⟩ := s
      change out * (j+2) + pos = n ∧ pos < j+2 at ih
      dsimp only
      split <;> dsimp only <;> try rw [Nat.succ_mul]
      all_goals omega
  have h := inv t
  symm
  apply Nat.div_eq_of_lt_le
  · omega
  · rw [Nat.succ_mul]
    omega

/-- Each outgoing pulse is passed on in the very same joint step. -/
def cascade (j : Nat) : Nat → Nat → Nat
  | 0, t => t
  | d+1, t => (scan j (cascade j d t)).1

theorem first (j d t : Nat) : 0 < cascade j d t ↔ (j+2)^d ≤ t := by
  have eq (k : Nat) : cascade j k t = t / (j+2)^k := by
    induction k with
    | zero => simp [cascade]
    | succ k ih =>
      rw [cascade, signals, ih, Nat.div_div_eq_div_mul, Nat.pow_succ]
  rw [eq]
  change 1 ≤ t / (j+2)^d ↔ _
  rw [Nat.le_div_iff_mul_le (Nat.pow_pos (by omega)), Nat.one_mul]

def horizon (d j : Nat) := 2*j+3+(j+2)^d
def image (k t : Nat) := 2*k*(t+1)*(2*t+1)

theorem backward (d i j : Nat) : horizon d i ≤ horizon d j ↔ i ≤ j := by
  have strict (x y : Nat) (h : x < y) : horizon d x < horizon d y := by
    have := Nat.pow_le_pow_left (show x+2 ≤ y+2 by omega) d
    unfold horizon
    omega
  constructor
  · intro h
    exact Nat.le_of_not_lt (fun hi => (Nat.not_lt_of_le h) (strict j i hi))
  · intro h
    rcases Nat.eq_or_lt_of_le h with eq | lt
    · exact Nat.le_of_eq (congrArg (horizon d) eq)
    · exact Nat.le_of_lt (strict i j lt)

theorem forward (k i j : Nat) (hk : 0 < k) : image k i ≤ image k j ↔ i ≤ j := by
  have strict (x y : Nat) (h : x < y) : image k x < image k y := by
    have a := Nat.mul_lt_mul_of_pos_left (Nat.succ_lt_succ h) (show 0 < 2*k by omega)
    exact Nat.lt_of_lt_of_le (Nat.mul_lt_mul_of_pos_right a (show 0 < 2*x+1 by omega))
      (Nat.mul_le_mul_left _ (show 2*x+1 ≤ 2*y+1 by omega))
  constructor
  · intro h
    exact Nat.le_of_not_lt (fun hi => (Nat.not_lt_of_le h) (strict j i hi))
  · intro h
    exact Nat.mul_le_mul (Nat.mul_le_mul_left _ (Nat.succ_le_succ h)) (by omega)

#print axioms signals
#print axioms first
#print axioms backward
#print axioms forward
end UnaryTiming
