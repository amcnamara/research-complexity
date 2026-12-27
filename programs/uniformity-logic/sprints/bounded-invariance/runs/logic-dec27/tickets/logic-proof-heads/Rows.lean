import Std

/- One checked initial row. Each successful pair advances the trailer to
   the old leader's start. The last row is read again only after success. -/
namespace HeadRows

variable {R : Type} [DecidableEq R]

def verify (step : R → R) (out : R → List Bool) (fallback : List Bool)
    (r : R) : List R → List Bool
  | [] => out r
  | s :: tail =>
      if s = step r then verify step out fallback s tail else fallback

def run (step : R → R) (r : R) : Nat → R
  | 0 => r
  | n+1 => run step (step r) n

def history (step : R → R) (r : R) : Nat → List R
  | 0 => []
  | n+1 => step r :: history step (step r) n

theorem release (step : R → R) (out : R → List Bool) (fallback : List Bool)
    (r : R) (rows : List R) :
    verify step out fallback r rows =
      if rows = history step r rows.length
      then out (run step r rows.length) else fallback := by
  induction rows generalizing r with
  | nil => simp [verify, history, run]
  | cons x xs ih =>
    by_cases e : x = step r
    · subst x
      simp [verify, history, run, ih]
    · simp [verify, history, e]

theorem monotonePower (a b d : Nat) (h : a < b) (hd : 0 < d) :
    a^d < b^d :=
  Nat.pow_lt_pow_left h (Nat.ne_of_gt hd)

theorem padFits (t w d : Nat) (hw : t+1 ≤ w) (hd : 2 ≤ d) :
    (t+1) * w ≤ w^d := by
  have h : 0 < w := by omega
  have hh := Nat.pow_le_pow_right h hd
  rw [Nat.pow_two] at hh
  exact Nat.le_trans (Nat.mul_le_mul_right w hw) hh

theorem headerFits (n t w d : Nat) (hn : n ≤ t) (hw : t+2 ≤ w) (hd : 2 ≤ d) :
    n+1 ≤ w^d - (t+1)*w := by
  have h := padFits (t+1) w d hw hd
  rw [Nat.succ_mul] at h
  omega

/- Offsets count consumed data bits from the first bit of the proof.
   The leader is at the right marker when its offset is w^d. -/
def pad (t w d : Nat) := w^d - (t+1)*w

theorem lastPosition (t w d : Nat) (hw : t+1 ≤ w) (hd : 2 ≤ d) :
    pad t w d + t*w + w = w^d := by
  have h := padFits t w d hw hd
  unfold pad
  rw [Nat.succ_mul] at h ⊢
  omega

theorem pairPosition (t w d i j : Nat) (hw : t+1 ≤ w) (hd : 2 ≤ d)
    (hi : i < t) (hj : j ≤ w) :
    let a := pad t w d + i*w + j
    let b := pad t w d + (i+1)*w + j
    b ≤ w^d ∧ (b-a)^d ≤ w^d := by
  have h := lastPosition t w d hw hd
  have hle := Nat.mul_le_mul_right w hi
  rw [Nat.succ_mul] at hle
  dsimp
  rw [Nat.succ_mul]
  constructor
  · omega
  · have g : pad t w d + (i*w+w) + j - (pad t w d + i*w + j) = w := by omega
    rw [g]
    exact Nat.le_refl _

theorem rampOrDrain (w d j : Nat) (hj : j ≤ w) :
    j^d ≤ w^d ∧ (w-j)^d ≤ w^d :=
  ⟨Nat.pow_le_pow_left hj _, Nat.pow_le_pow_left (Nat.sub_le _ _) _⟩

#print axioms release
#print axioms monotonePower
#print axioms headerFits
#print axioms lastPosition
#print axioms pairPosition
#print axioms rampOrDrain
end HeadRows
