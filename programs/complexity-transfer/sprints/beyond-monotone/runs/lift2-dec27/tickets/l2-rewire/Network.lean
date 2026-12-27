import Std

/- A program is a topologically ordered list of binary monotone gates.
   Fan-out is free. Each instruction pushes its value into slot zero,
   retaining every other wire at the next slot. A change of library
   values runs exactly the same program, including shared subgraphs. -/
namespace Rewire

abbrev Env := Nat → Bool

structure Gate where
  useAnd : Bool
  left : Nat
  right : Nat

def combine (op a b : Bool) : Bool := if op then a && b else a || b

def push (g : Gate) (x : Env) : Env
  | 0 => combine g.useAnd (x g.left) (x g.right)
  | i + 1 => x i

def run : List Gate → Env → Env
  | [], x => x
  | g :: gs, x => run gs (push g x)

def Below (x y : Env) : Prop := ∀ i, x i = true → y i = true

theorem run_mono (net : List Gate) {x y : Env} (h : Below x y) :
    Below (run net x) (run net y) := by
  induction net generalizing x y with
  | nil => exact h
  | cons g gs ih =>
    apply ih
    intro i
    cases i with
    | succ j => exact h j
    | zero =>
      have mono : ∀ op a b c d : Bool, (a = true → c = true) →
          (b = true → d = true) → combine op a b = true → combine op c d = true := by
        decide
      exact mono _ _ _ _ _ (h g.left) (h g.right)

theorem uniform (net : List Gate) (c : Bool) :
    run net (fun _ => c) = (fun _ => c) := by
  induction net with
  | nil => rfl
  | cons g gs ih =>
    have eq : push g (fun _ => c) = (fun _ => c) := by
      funext i
      cases i with
      | succ => rfl
      | zero =>
        have idem : ∀ op a, combine op a a = a := by decide
        exact idem g.useAnd c
    rw [run, eq, ih]

/-- The same readout address may be used for several outgoing uses.
    Rows and columns may be any two specified restrictions. -/
theorem substitute {A B : Type} (net : List Gate) (addr : Nat)
    (beforeX afterX : A → Env) (beforeY afterY : B → Env)
    (more : ∀ a, Below (beforeX a) (afterX a))
    (less : ∀ b, Below (afterY b) (beforeY b))
    (yes : ∀ a, run net (beforeX a) addr = true)
    (no : ∀ b, run net (beforeY b) addr = false) :
    (∀ a, run net (afterX a) addr = true) ∧
    (∀ b, run net (afterY b) addr = false) := by
  refine ⟨fun a => run_mono net (more a) addr (yes a), ?_⟩
  intro b
  cases h : run net (afterY b) addr with
  | false => rfl
  | true =>
    have h' := run_mono net (less b) addr h
    rw [no b] at h'
    contradiction

/-- A common replacement is constrained exactly on the two care sets. -/
theorem care (low high live r : Bool) (ordered : low = true → high = true)
    (ok : (if live then high else low) = true) :
    (if r then high else low) = true ↔ (low = false → r = true) := by
  revert low high live r
  decide

theorem careNeg (low high live r : Bool) (ordered : low = true → high = true)
    (ok : (if live then high else low) = false) :
    (if r then high else low) = false ↔ (high = true → r = false) := by
  revert low high live r
  decide

def mask (a b : Bool) (x : Env) : Env := fun i => (a && x i) || b

/-- A zero first control (on a row with B=0) and a one second control
    (on a column) force constant outputs, regardless of all other bits. -/
theorem needsA (net : List Gate) (addr : Nat) (x : Env) (a : Bool)
    (good : run net (mask a false x) addr = true) : a = true := by
  cases a with
  | true => rfl
  | false =>
    have h : mask false false x = (fun _ => false) := by funext i; simp [mask]
    rw [h, uniform] at good
    contradiction

theorem needsLowB (net : List Gate) (addr : Nat) (x : Env) (a b : Bool)
    (good : run net (mask a b x) addr = false) : b = false := by
  cases b with
  | false => rfl
  | true =>
    have h : mask a true x = (fun _ => true) := by funext i; simp [mask]
    rw [h, uniform] at good
    contradiction

theorem passage (net : List Gate) (x y : Env) (b a : Bool) (i : Nat)
    (hx : run net x i = true) (hy : run net y i = false) :
    run net (mask true b x) i = true ∧ run net (mask a false y) i = false := by
  have up : Below x (mask true b x) := by
    intro j hj
    simp [mask, hj]
  have down : Below (mask a false y) y := by
    intro j hj
    simp [mask] at hj
    exact hj.2
  refine ⟨run_mono net up i hx, ?_⟩
  cases h : run net (mask a false y) i with
  | false => rfl
  | true =>
    have ht := run_mono net down i h
    rw [hy] at ht
    contradiction

/-- At a corresponding unmasked forward input the conjunction child
    and then the old input itself still offer a traversal. -/
theorem leaveAtInput (a b : Bool) :
    (true && true || b) = true ∧ (a && false || false) = false ∧
    (true && true) = true ∧ (a && false) = false := by
  revert a b
  decide

#print axioms run_mono
#print axioms uniform
#print axioms substitute
#print axioms care
#print axioms careNeg
#print axioms needsA
#print axioms needsLowB
#print axioms passage
#print axioms leaveAtInput

end Rewire
