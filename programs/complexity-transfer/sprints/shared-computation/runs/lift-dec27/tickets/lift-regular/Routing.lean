import Std

/-!
Local parity and cube invariants of the two-address construction in proof.md.
A tree has a single incoming wire (possibly the link to another tree).
A leaf is the tuple itself. Its equation here specifies the incident bit.
-/

namespace LiftRegular

inductive Tree (α : Type) where
  | tip : α → Tree α
  | fork : Tree α → Tree α → Tree α

variable {α β : Type}

def leaves : Tree α → List α
  | .tip a => [a]
  | .fork l r => leaves l ++ leaves r

/-- Reading the two-entry table (false,b) at the address chosen by Alice. -/
def readBit (on b : Bool) : Bool := if on then b else false

variable [DecidableEq α] [DecidableEq β]

def wire (x : α) (b : Bool) (t : Tree α) : Bool :=
  readBit (decide (x ∈ leaves t)) b

def Balanced (x : α) (b : Bool) : Tree α → Bool → Prop
  | .tip a, incoming => incoming = readBit (decide (x = a)) b
  | .fork l r, incoming =>
      incoming = xor (wire x b l) (wire x b r) ∧
      Balanced x b l (wire x b l) ∧ Balanced x b r (wire x b r)

/-- All internal parities and every leaf bit, even if no leaf was selected. -/
theorem route (x : α) (b : Bool) (t : Tree α) (nd : (leaves t).Nodup) :
    Balanced x b t (wire x b t) := by
  induction t with
  | tip a => simp [Balanced, wire, leaves]
  | fork l r il ir =>
    obtain ⟨hl, hr, sep⟩ := List.pairwise_append.mp nd
    refine ⟨?_, il hl, ir hr⟩
    by_cases xl : x ∈ leaves l
    · have xr : x ∉ leaves r := fun h => sep x xl x h rfl
      simp [wire, readBit, leaves, xl, xr]
    · simp [wire, readBit, leaves, xl]

/-- Opposite trees can have different tuple types. Membership of the selected
tuple in either tree is exactly the same address test on the common edge. -/
theorem pair_link (x : α) (y : β) (b on : Bool) (l : Tree α) (r : Tree β)
    (hl : (leaves l).Nodup) (hr : (leaves r).Nodup)
    (left : x ∈ leaves l ↔ on = true) (right : y ∈ leaves r ↔ on = true) :
    Balanced x b l (readBit on b) ∧ Balanced y b r (readBit on b) := by
  have h := And.intro (route x b l hl) (route y b r hr)
  unfold wire at h
  simpa only [left, right, Bool.decide_eq_true] using h

/-- At the charge vertex there are three descending edges and no incoming
edge. Flatten two binary forks in the proof to obtain this degree-three root. -/
theorem charge (x : α) (l m r : Tree α)
    (nd : (leaves l ++ (leaves m ++ leaves r)).Nodup)
    (hx : x ∈ leaves l ++ (leaves m ++ leaves r)) :
    xor (wire x true l) (xor (wire x true m) (wire x true r)) = true ∧
      Balanced x true l (wire x true l) ∧ Balanced x true m (wire x true m) ∧
      Balanced x true r (wire x true r) := by
  obtain ⟨top, bl, mid, bm, br⟩ := route x true (.fork l (.fork m r)) nd
  refine ⟨?_, bl, bm, br⟩
  rw [← mid, ← top]
  simp only [wire, readBit, leaves, hx, decide_true, if_true]

/-- The last argument is the charge wire at a degree-two source vertex,
and the third data wire at an ordinary vertex. -/
theorem tuple_defect (chosen a b c : Bool) :
    xor (readBit chosen a) (xor (readBit chosen b) (readBit chosen c)) =
      readBit chosen (xor a (xor b c)) := by
  cases chosen <;> rfl

/-- Split an edge carrying z at the unique charged source vertex.
The far endpoint still sees z. The new vertex always has parity one. -/
theorem subdivide (z other : Bool) :
    xor (!z) z = true ∧ xor (!z) other = xor true (xor z other) := by
  cases z <;> cases other <;> decide

/-- A target coordinate is constant or reads one source bit with a fixed sign.
A node pays for at most one source position per fixed target position. -/
def project {I : Type} (w : I → Bool) (c : Option I × Bool) : Bool :=
  match c.1 with
  | none => c.2
  | some i => xor (w i) c.2

theorem fixed_row {I J : Type} (f : J → Option I × Bool) (p : List J) :
    ∃ paid : List I, paid.length ≤ p.length ∧ ∀ x y : I → Bool,
      (∀ i ∈ paid, x i = y i) → ∀ j ∈ p, project x (f j) = project y (f j) := by
  refine ⟨p.filterMap (fun j => (f j).1), List.length_filterMap_le _ _, ?_⟩
  intro x y agree j hj
  unfold project
  cases h : (f j).1 with
  | none => rfl
  | some i =>
    have : x i = y i := agree i (List.mem_filterMap.mpr ⟨j, hj, h⟩)
    simp [this]

#print axioms route
#print axioms pair_link
#print axioms charge
#print axioms tuple_defect
#print axioms subdivide
#print axioms fixed_row

end LiftRegular
