import Std

namespace MiddleTour

/- A virtual pair can extend outside the physical interval.
   The guard prevents both invalid exchanges. -/
def lower (h phase : Int) := if (h-phase)%2 = 0 then h else h-1

def move (x : Int → Bool) (d phase h : Int) :=
  let i := lower h phase
  if x i ≠ x (-1) ∧ x i ≠ x d then 2*i+1-h else h

theorem pair (h phase : Int) :
    lower (2*lower h phase+1-h) phase = lower h phase := by
  unfold lower
  split <;> split <;> omega

theorem reverse (x : Int → Bool) (d phase h : Int) :
    move x d phase (move x d phase h) = h := by
  unfold move
  dsimp only
  split
  · rw [pair, if_pos (by assumption)]
    omega
  · rfl

theorem legal {d h : Int} (x : Int → Bool) (phase : Int)
    (left : 0 ≤ h) (right : h ≤ d) :
    0 ≤ move x d phase h ∧ move x d phase h ≤ d ∧
    0 ≤ 1 + move x d phase h - h ∧ 1 + move x d phase h - h ≤ 2 := by
  unfold move
  dsimp only
  split
  · rename_i swap
    have lo : lower h phase ≠ -1 := fun e => swap.1 (congrArg x e)
    have hi : lower h phase ≠ d := fun e => swap.2 (congrArg x e)
    unfold lower at *
    split <;> omega
  · omega

def adjacent (i h : Int) :=
  if h = i then i+1 else if h = i+1 then i else h

def impulse (i : Int) (j : Int) : Bool := decide (j = i)

theorem one {i d : Int} (h : Int) (lo : 0 ≤ i) (hi : i < d) :
    move (impulse i) d i h = adjacent i h := by
  have a : (-1 : Int) ≠ i := by omega
  have b : d ≠ i := by omega
  simp only [move, impulse, a, b, decide_false, ne_eq, decide_eq_false_iff_not,
    Decidable.not_not, and_self]
  unfold adjacent lower
  repeat' first | split | omega

/- Process the pulse from index d-1 down to 0. -/
def sweep : Nat → Int → Int
  | 0, h => h
  | n+1, h => sweep n (adjacent n h)

theorem turn (d : Nat) (h : Int) (nonneg : 0 ≤ h) :
    sweep d h = if h = d then 0 else if h < d then h+1 else h := by
  induction d generalizing h with
  | zero =>
    simp only [sweep]
    repeat' first | split | omega
  | succ d ih =>
    have h0 : 0 ≤ adjacent d h := by
      unfold adjacent
      repeat' first | split | omega
    rw [sweep, ih _ h0]
    unfold adjacent
    repeat' first | split | omega

#print axioms reverse
#print axioms legal
#print axioms one
#print axioms turn

end MiddleTour
