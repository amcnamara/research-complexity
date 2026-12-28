import Std

namespace Setup

abbrev Address := Nat × Bool

def place (x : Int) : Address := (x.natAbs, decide (x < 0))
def readPos (a : Address) : Int := if a.2 then -(a.1 : Int) else (a.1 : Int)
def reflect (a : Address) : Address :=
  (a.1, if a.1 = 0 then false else !a.2)

theorem inverse (x : Int) : readPos (place x) = x := by
  simp only [readPos, place]
  split <;> simp_all only [decide_eq_true_eq] <;> omega

theorem inject (x y : Int) : place x = place y ↔ x = y := by
  constructor
  · intro h
    simpa only [inverse] using congrArg readPos h
  · intro eq
    rw [eq]

theorem reflected (d : Int) : reflect (place d) = place (-d) := by
  by_cases h : d = 0
  · subst d
    rfl
  · by_cases sign : d < 0
    · simp [reflect, place, h, sign, show ¬ -d < 0 by omega]
    · simp [reflect, place, h, sign, show -d < 0 by omega]

-- Arithmetic description of the one-place shift and track change.
-- The physical move and sign update need only the zero flag and sign.
def shift (a : Address) (v : Int) := place (readPos a + v)

theorem localMotion (x d v : Int) (unit : v.natAbs ≤ 1) :
    let a := place (x-d)
    let b := shift a v
    b = place (x+v-d) ∧ ((a.1 : Int) - b.1).natAbs = v.natAbs := by
  simp only [shift, inverse]
  constructor
  · rw [show x-d+v = x+v-d by omega]
  · simp only [place]
    omega

structure Output (Q A : Type) where
  state : Q
  letter : A
  move : Int
  unit : move.natAbs ≤ 1
  advance : Bool

structure Config (Q A X : Type) where
  state : Q
  tape : X → A
  pos : X
  count : Nat

variable {Q A : Type}

-- The same zero is presented on every step. A retained verdict is a
-- state whose transition program drains the input.
def step {X : Type} [DecidableEq X] (machine : Q → A → Output Q A)
    (move : X → Int → X) (c : Config Q A X) : Config Q A X :=
  let o := machine c.state (c.tape c.pos)
  ⟨o.state, fun y => if y = c.pos then o.letter else c.tape y,
    move c.pos o.move, c.count + o.advance.toNat⟩

structure Represents (d : Int) (c : Config Q A Int) (f : Config Q A Address) : Prop where
  state : f.state = c.state
  count : f.count = c.count
  pos : f.pos = place (c.pos - d)
  image : ∀ x, f.tape (place (x - d)) = c.tape x

variable (machine : Q → A → Output Q A)

theorem oneStep (d : Int) (c : Config Q A Int) (f : Config Q A Address)
    (h : Represents d c f) :
    Represents d (step machine (· + ·) c) (step machine shift f) := by
  constructor
  · simp only [step, h.state, h.pos, h.image]
  · simp only [step, h.state, h.pos, h.image, h.count]
  · simp only [step, h.state, h.pos, h.image, shift, inverse, inject]
    omega
  · intro x
    simp only [step, h.state, h.pos, h.image, inject, show x - d = c.pos - d ↔ x = c.pos by omega]

def run {X : Type} (next : X → X) (initial : X) : Nat → X
  | 0 => initial
  | n+1 => next (run next initial n)

def fresh {X : Type} (q : Q) (blank : A) (x : X) : Config Q A X :=
  ⟨q, fun _ => blank, x, 0⟩

variable (q : Q) (blank : A)

def actual (u : Nat) := run (step machine (· + ·)) (fresh q blank (0 : Int)) u
def folded (a : Address) (u : Nat) := run (step machine shift) (fresh q blank a) u

theorem agrees (d : Int) (u : Nat) :
    Represents d (actual machine q blank u) (folded machine q blank (place (-d)) u) := by
  induction u with
  | zero =>
    constructor <;> simp [actual, folded, run, fresh]
  | succ u ih => exact oneStep machine _ _ _ ih

/-- The first destination is the only positional information retained.
    The second run ends at the fold with the whole image in its coordinates. -/
theorem twoPass (u : Nat) :
    let c := actual machine q blank u
    let f := folded machine q blank (place 0) u
    let g := folded machine q blank (reflect f.pos) u
    f.pos = place c.pos ∧ g.pos = place 0 ∧ Represents c.pos c g := by
  let c := actual machine q blank u
  have atEnd : (folded machine q blank (place 0) u).pos = place c.pos := by
    simpa [c] using (agrees machine q blank 0 u).pos
  refine ⟨atEnd, ?_⟩
  simp only [atEnd, reflected]
  have repr := agrees machine q blank c.pos u
  exact ⟨by simpa [c] using repr.pos, repr⟩

def trials (f : Nat → Nat) : Nat → Nat
  | 0 => 0
  | n+1 => trials f n + (n+1) * f n

theorem generalSum (f : Nat → Nat) (n bound : Nat)
    (cost : ∀ i, i < n → f i ≤ bound) :
    trials f n ≤ n * n * bound := by
  induction n with
  | zero => simp [trials]
  | succ n ih =>
    have inc := Nat.mul_le_mul_left (n+1) (cost n (by omega))
    have prev := ih (fun i hi => cost i (by omega))
    rw [trials]
    apply Nat.le_trans (Nat.add_le_add prev inc)
    rw [← Nat.add_mul]
    apply Nat.mul_le_mul_right
    rw [Nat.succ_mul, Nat.mul_succ]
    omega

theorem linearSum (f : Nat → Nat) (n c : Nat)
    (cost : ∀ i, i < n → f i ≤ c * 2^i) :
    trials f n ≤ n * (c * 2^n) := by
  induction n with
  | zero => simp [trials]
  | succ n ih =>
    have inc := Nat.mul_le_mul_left (n+1) (cost n (by omega))
    have prev := ih (fun i hi => cost i (by omega))
    rw [trials, Nat.pow_succ, ← Nat.mul_assoc c, ← Nat.mul_assoc (n+1), Nat.mul_two]
    exact Nat.add_le_add (Nat.le_trans prev (Nat.mul_le_mul_right _ (Nat.le_succ n))) inc

#print axioms reflected
#print axioms localMotion
#print axioms agrees
#print axioms twoPass
#print axioms generalSum
#print axioms linearSum
end Setup
