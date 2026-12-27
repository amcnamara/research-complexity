import Std

namespace Grow

/-- A direct gate w_i AND y with only one output for w_i cannot carry
    information on a sensitivity test if y is false. Same for OR. -/
theorem neutral (op : Bool → Bool → Bool)
    (basis : op = Bool.and ∨ op = Bool.or) (y : Bool)
    (forced : op false y ≠ op true y) (b : Bool) : op b y = b := by
  rcases basis with rfl|rfl <;> cases y <;> cases b <;> first | rfl | contradiction

/-- Charge pins even when two direct readers meet, or a successor is
    itself a direct reader. Doubles and sole inverters propagate. -/
theorem savings (r single both direct next : Nat)
    (raw : 2*r ≤ direct + both + single + 1)
    (capacity : 2*(both + single) ≤ direct + 2*next) :
    4*r ≤ 3*(direct + next) + 2 := by
  omega

variable {I A : Type}
abbrev Bits (T : Type) := T → Bool

/-- A gate may read the raw word of just one block and all earlier
    answers. All other raw inputs are fixed under the restriction. -/
structure Node (I A : Type) where
  owner : Option I
  gate : A → List Bool → Bool

def run (fixed : A) (word : I → A) : List (Node I A) → List Bool
  | [] => []
  | g :: gs =>
    let a := run fixed word gs
    let d := g.owner.elim fixed word
    g.gate d a :: a

/-- Splice a different accepted representative at each block.
    Equal record here means the full gate trace after filling in
    deterministic unrecorded gates. -/
theorem splice (fixed : A) (words : I → I → A) (base : I → A)
    (gs : List (Node I A)) (h : ∀ i, run fixed (words i) gs = run fixed base gs) :
    run fixed (fun i => words i i) gs = run fixed base gs := by
  induction gs with
  | nil => rfl
  | cons g gs ih =>
    simp only [run, List.cons.injEq] at h ⊢
    have tail := ih (fun i => (h i).2)
    rw [tail]
    refine ⟨?_, rfl⟩
    cases ho : g.owner with
    | none => rfl
    | some i =>
      have a := (h i).1
      rw [(h i).2, ho] at a
      exact a

/-- Copy one side on every orbit according to the chosen mask.
    Outside the orbits the original table has a fixed value. -/
theorem reset (flip : I → I) (side pick : I → Bool)
    (toggle : ∀ i, side (flip i) = !(side i))
    (stable : ∀ i, pick (flip i) = pick i) (f : I → A)
    (inv : ∀ i, flip (flip i) = i) (i : I) :
    let g := fun j => f (if side j = pick j then j else flip j)
    g (flip i) = g i := by
  simp only [toggle, stable, inv]
  cases side i <;> cases pick i <;> rfl

/-- Loss relative to r' full cells after taking two projections,
    one supported on each side of a mask. -/
theorem update (r r' d kept err left right deficit value : Nat)
    (child : 2*(r*d) ≤ left + right + deficit)
    (near : 2*r ≤ kept + err) (fit : r' ≤ 2*r)
    (project : left + right ≤ value + (2*r - min r' kept)*d) :
    r'*d ≤ value + deficit + err*d := by
  have h : r' + (2*r - min r' kept) ≤ 2*r + err := by omega
  have h' := Nat.mul_le_mul_right d h
  rw [Nat.add_mul, Nat.add_mul, Nat.mul_assoc] at h'
  omega

#print axioms neutral
#print axioms savings
#print axioms splice
#print axioms reset
#print axioms update
end Grow
