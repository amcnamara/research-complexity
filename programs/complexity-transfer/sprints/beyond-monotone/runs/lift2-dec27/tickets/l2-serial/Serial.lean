import Std

/-!
Every signal below denotes one Boolean value at an arbitrary complete input.
Paired wires, in contrast to an application of !, require no new negation.
The endpoint evaluator uses ! only on signals independent of previous cuts.
-/
namespace Serial

abbrev Wire := Bool × Bool
def rails (x : Bool) : Wire := (x, !x)
def step (a b : Bool) (prev : Wire) : Wire :=
  ((!a) && ((!b) || prev.2), a || (b && prev.1))

theorem split (f : Bool → Bool) (ordered : f false ≤ f true) (z : Bool) :
    step (f false) (f true) (rails z) = rails (!(f z)) := by
  cases z <;> cases h₀ : f false <;> cases h₁ : f true <;>
    simp_all [step, rails] <;> exact absurd ordered (by decide)

-- A stage is a one-input monotone map after fixing the raw input.
def direct (z : Bool) : List (Bool → Bool) → List Bool
  | [] => []
  | f :: fs => (!(f z)) :: direct (!(f z)) fs

def flat (p : Wire) : List (Bool → Bool) → List Wire
  | [] => []
  | f :: fs =>
      let q := step (f false) (f true) p
      q :: flat q fs

theorem flatten (fs : List (Bool → Bool))
    (ok : ∀ f ∈ fs, f false ≤ f true) (z : Bool) :
    flat (rails z) fs = (direct z fs).map rails := by
  induction fs generalizing z with
  | nil => rfl
  | cons f fs ih =>
    have tail : ∀ g ∈ fs, g false ≤ g true := fun g h => ok g (by simp [h])
    simp only [direct, flat, List.map_cons, split f (ok f (by simp)), ih tail]

-- One saved pair of comparator inputs suffices for the reverse traversal.
theorem restore (x y : Bool) :
    let lo := x && y
    let hi := x || y
    (((!hi) || (y && (!lo))), ((!hi) || (x && (!lo)))) = (!x, !y) := by
  revert x y
  decide


-- New low and high cuts are l and h.  The old reference is p.
structure Front where
  z : Bool
  p : Bool
  np : Bool

structure Pair where
  lo : Bool
  hi : Bool
  deriving DecidableEq

-- The current pair is reset at the reference, which lies between its two bits.
-- The complement of the reference has already been recovered separately.
abbrev Accurate (s : Front) (pair : Pair) : Prop :=
  pair.lo ≤ s.p ∧ s.p ≤ pair.hi ∧ s.np = !s.p ∧
    (s.p = true → s.z = !pair.lo) ∧ (s.p = false → s.z = !pair.hi)

def output (s : Front) : Pair := ⟨s.z || s.np, s.z && s.np⟩
def neg (pair : Pair) : Pair := ⟨!pair.lo, !pair.hi⟩
def swap (z : Bool) (bits : Pair) := !(bits.lo || (bits.hi && z))

-- d = true keeps the upper bit as the next reference.
def selectBit (d : Bool) (r : Pair) : Bool := if d then r.hi else r.lo
def move (s : Front) (r : Pair) (d : Bool) (v : Pair) : Front :=
  ⟨swap s.z v, selectBit d r, selectBit d (output s)⟩
abbrev valid (s : Front) (r : Pair) (d : Bool) (v : Pair) : Prop :=
  v.lo ≤ selectBit d r ∧ selectBit d r ≤ v.hi ∧
  (if d then s.p ≤ v.lo else v.hi ≤ s.p)

theorem decode (z p np lo hi : Bool)
    (acc : Accurate ⟨z,p,np⟩ ⟨lo,hi⟩) :
    output ⟨z,p,np⟩ = neg ⟨lo,hi⟩ := by
  revert z p np lo hi
  decide

theorem newFront (z p np lo hi d a b : Bool)
    (acc : Accurate ⟨z,p,np⟩ ⟨lo,hi⟩)
    (h : valid ⟨z,p,np⟩ ⟨lo,hi⟩ d ⟨a,b⟩) :
    Accurate (move ⟨z,p,np⟩ ⟨lo,hi⟩ d ⟨a,b⟩) ⟨a,b⟩ := by
  revert z p np lo hi d a b
  decide

def init (p : Bool) (v : Pair) : Front :=
  let z := !p
  ⟨swap z v, p, z⟩

theorem base (p a b : Bool) (h : a ≤ p ∧ p ≤ b) :
    Accurate (init p ⟨a,b⟩) ⟨a,b⟩ := by
  revert p a b
  decide

abbrev Stages := List (Bool × Pair)
def follows (s : Front) (r : Pair) : Stages → Prop
  | [] => True
  | (d,v) :: rest => valid s r d v ∧ follows (move s r d v) v rest

def run (s : Front) (r : Pair) : Stages → List Pair
  | [] => [output s]
  | (d,v) :: rest => output s :: run (move s r d v) v rest

theorem allSteps (stages : Stages) (s : Front) (r : Pair)
    (acc : Accurate s r) (h : follows s r stages) :
    run s r stages = neg r :: stages.map (fun t => neg t.2) := by
  induction stages generalizing s r with
  | nil => exact congrArg (fun a => [a]) (decode s.z s.p s.np r.lo r.hi acc)
  | cons step stages ih =>
    rcases step with ⟨d, v⟩
    obtain ⟨ok, rest⟩ := h
    have nxt := newFront s.z s.p s.np r.lo r.hi d v.lo v.hi acc ok
    simp only [run, List.map_cons, decode s.z s.p s.np r.lo r.hi acc, ih _ _ nxt rest]

#print axioms flatten
#print axioms restore
#print axioms base
#print axioms allSteps
end Serial
