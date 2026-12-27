import Std

/-! Lists of data are newest first. A terminal linear summary of a binary
    convolution can be computed by a reverse pass. Algebra only. -/

namespace TapeOnline

abbrev Bits (ι : Type) := ι → Bool
variable {ι : Type}

def zero : Bits ι := fun _ => false
def plus (u v : Bits ι) : Bits ι := fun i => u i ^^ v i
def gate (x : Bool) (b : Bits ι) : Bits ι := if x then b else zero

def output (f : Nat → Bool) : List Bool → Bool
  | [] => false
  | x :: xs => (x && f 0) ^^ output (fun k => f (k+1)) xs

def summary (f : Nat → Bool) (A : Bits ι → Bits ι) (b : Bits ι) :
    List Bool → Bits ι
  | [] => zero
  | x :: xs => plus (gate (output f (x :: xs)) b) (A (summary f A b xs))

def weight (f : Nat → Bool) (A : Bits ι → Bits ι) (b : Bits ι) : Nat → Bits ι
  | 0 => gate (f 0) b
  | k+1 => plus (gate (f (k+1)) b) (A (weight f A b k))

def readBack (w : Nat → Bits ι) : List Bool → Bits ι
  | [] => zero
  | x :: xs => plus (gate x (w 0)) (readBack (fun k => w (k+1)) xs)

private theorem interchange (u v w z : Bits ι) :
    plus (plus u v) (plus w z) = plus (plus u w) (plus v z) := by
  funext i
  simp only [plus]
  cases u i <;> cases v i <;> cases w i <;> cases z i <;> rfl

private theorem regroup (u v w : Bits ι) :
    plus (plus u v) w = plus u (plus v w) := by
  funext i
  simp only [plus]
  cases u i <;> cases v i <;> cases w i <;> rfl

private theorem gate_xor (x y : Bool) (b : Bits ι) :
    gate (x ^^ y) b = plus (gate x b) (gate y b) := by
  funext i
  cases x <;> cases y <;> simp [gate, plus, zero]

private theorem step (A : Bits ι → Bits ι) (h0 : A zero = zero)
    (b : Bits ι) (x y : Bool) (z : Bits ι) :
    plus (gate (x && y) b) (A (gate x z)) =
      gate x (plus (gate y b) (A z)) := by
  cases x
  · simp [gate, h0]
    rfl
  · rfl

private theorem fuse (A : Bits ι → Bits ι) (h0 : A zero = zero)
    (hA : ∀ u v, A (plus u v) = plus (A u) (A v)) (b : Bits ι)
    (f : Nat → Bool) (w : Nat → Bits ι) (xs : List Bool) :
    plus (gate (output f xs) b) (A (readBack w xs)) =
      readBack (fun k => plus (gate (f k) b) (A (w k))) xs := by
  induction xs generalizing f w with
  | nil =>
    rw [output, readBack, h0]
    rfl
  | cons x xs ih =>
    rw [output, gate_xor, readBack, hA, interchange, step A h0, ih]
    rfl

/-- Applying an additive state update to each answer in order gives the
    weighted sum of inputs with weights generated from the pattern. -/
theorem terminal (A : Bits ι → Bits ι) (h0 : A zero = zero)
    (hA : ∀ u v, A (plus u v) = plus (A u) (A v))
    (f : Nat → Bool) (b : Bits ι) (xs : List Bool) :
    summary f A b xs = readBack (weight f A b) xs := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    rw [summary, output, gate_xor, ih, regroup, fuse A h0 hA, readBack, weight]
    cases x <;> rfl

#print axioms terminal
end TapeOnline
