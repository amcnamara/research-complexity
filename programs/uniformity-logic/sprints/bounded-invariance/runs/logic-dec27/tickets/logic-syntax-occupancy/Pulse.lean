import Std

namespace CircuitPulse

/- The two coordinates b,x are indexed by absolute block positions.
   At tick t the rear block is t and the leader block is t+d. -/
abbrev Bits := Nat → Bool

def rule (b x : Bool) : Bool := (b ^^ x) ^^ true

def valid (d : Nat) (b x : Bits) (t : Nat) : Prop :=
  b (t+d) = rule (b t) (x t)

def flip (n : Nat) (b : Bits) : Bits :=
  fun j => if j = n then !(b j) else b j

theorem complement (a x : Bool) : rule (!a) x = !(rule a x) := by
  cases a <;> cases x <;> rfl

theorem inverse (n : Nat) (b : Bits) : flip n (flip n b) = b := by
  funext j
  simp only [flip]
  split <;> simp

theorem times {d i t : Nat} {b x : Bits} (pos : 0 < d) (matchAt : valid d b x t) :
    ¬valid d (flip (i+d) b) x t ↔ t = i ∨ t = i+d := by
  unfold valid at *
  simp only [flip]
  split <;> split
  · omega
  · simp [matchAt]
    omega
  · simp [complement, matchAt]
    omega
  · simp [matchAt]
    omega

/-- The stored part of the b row before testing its incoming symbol. -/
def window (d t : Nat) (b : Bits) : Fin d → Bool :=
  fun j => b (t+j.val)

theorem restored {d i t : Nat} (b : Bits) (away : t ≤ i ∨ i+d < t) :
    window d t (flip (i+d) b) = window d t b := by
  funext j
  have h := j.isLt
  simp only [window, flip]
  rw [if_neg (by omega)]

theorem position {d i t : Nat} (b : Bits) (lo : i < t) (hi : t ≤ i+d)
    (j : Fin d) :
    window d t (flip (i+d) b) j =
    if j.val = d-(t-i) then !(window d t b j) else window d t b j := by
  have eq : t+j.val = i+d ↔ j.val = d-(t-i) := by omega
  simp only [window, flip, eq]

/-- Undo the altered row at a known offset without needing the starting
    time of either proposed interruption. -/
theorem recover {d i t i' t' : Nat} (b c : Bits)
    (lo : i < t) (hi : t ≤ i+d) (lo' : i' < t') (hi' : t' ≤ i'+d)
    (lag : t-i = t'-i')
    (same : window d t (flip (i+d) b) = window d t' (flip (i'+d) c)) :
    window d t b = window d t' c := by
  funext j
  have atJ := congrFun same j
  rw [position b lo hi, position c lo' hi', lag] at atJ
  split at atJ <;> simpa using atJ

#print axioms times
#print axioms restored
#print axioms position
#print axioms recover
end CircuitPulse
