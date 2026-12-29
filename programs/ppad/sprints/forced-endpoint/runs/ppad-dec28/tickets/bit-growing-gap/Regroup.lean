import Std

namespace GrowingGap

abbrev Pair (X : Type) := X × X
variable {X Y Z : Type}

def edge (x y : Pair X) : Prop := x.1 ≠ y.1 ∧ x.2 ≠ y.2

def active (R : Pair X → Prop) (x : Pair X) : Prop :=
  R x ∧ ∃ y, R y ∧ edge x y

def coarse (row col : X → Y) (x : Pair X) : Pair Y := (row x.1, col x.2)

/-- At a prepared grid only singleton groups can stand at an isolated cell.
The maps need be meaningful only on the current fine projections. -/
structure Prepared (R : Pair X → Prop) (G : Pair Y → Prop) (row col : X → Y) : Prop where
  represented : ∀ x, R x → G (coarse row col x)
  single : ∀ x, R x → ¬ active G (coarse row col x) →
    ∀ y, R y → (row x.1 = row y.1 → x.1 = y.1) ∧ (col x.2 = col y.2 → x.2 = y.2)

variable {R R' : Pair X → Prop} {G : Pair Y → Prop} {row col : X → Y} {x : Pair X}

theorem liftActive (ready : Prepared R G row col) (a : active R x) :
    active G (coarse row col x) := by
  refine Classical.byContradiction fun isolated => ?_
  obtain ⟨rx,y,ry,h,v⟩ := a
  obtain ⟨hr,hc⟩ := ready.single x rx isolated y ry
  exact isolated ⟨ready.represented x rx, coarse row col y, ready.represented y ry,
    fun eq => h (hr eq), fun eq => v (hc eq)⟩

theorem retained (smaller : ∀ y, R' y → R y) (a : active R' x) : active R x := by
  obtain ⟨rx,y,ry,e⟩ := a
  exact ⟨smaller x rx, y, smaller y ry, e⟩

-- The accepted prefix uses fixed code coordinates across all preparations.
theorem preserve (ready : Prepared R G row col) (smaller : ∀ y, R' y → R y)
    (code : Nat → Z) (old fresh : Nat → Z) (c t : Nat)
    (accepted : active R x → ∀ j, j < c → old j = code j)
    (checked : active G (coarse row col x) → ∀ j, j < t → fresh j = code (c + j))
    (later : active R' x) :
    ∀ j, j < c + t → (if j < c then old j else fresh (j-c)) = code j := by
  have was := retained smaller later
  intro j bound
  split
  · exact accepted was j (by omega)
  · have hj := checked (liftActive ready was) (j-c) (by omega)
    rwa [show c + (j-c) = j by omega] at hj

/-- A projection and its center size along the two axes. -/
structure Sizes where
  x : Nat
  y : Nat
  u : Nat
  v : Nat

def shrinks (a b : Sizes) := b.x ≤ a.x ∧ b.y ≤ a.y

def nested (a b : Sizes) := shrinks a b ∧ 2*b.u ≤ a.x ∧ 2*b.v ≤ a.y

-- A row departure loses the old row center from the NEW CENTER only.
-- All surviving columns are in the old column center.
def leavesRow (a b : Sizes) := b.u + a.u ≤ a.x ∧ b.y ≤ a.v ∧ 2*b.v ≤ a.y ∧ b.y ≤ 6*b.v
def leavesCol (a b : Sizes) := b.v + a.v ≤ a.y ∧ b.x ≤ a.u ∧ 2*b.u ≤ a.x ∧ b.x ≤ 6*b.u
def leaves (a b : Sizes) := shrinks a b ∧ (leavesRow a b ∨ leavesCol a b)

theorem child (before part childSize : Nat) (proper : part < before)
    (half : 2*childSize ≤ part+1) : 2*childSize ≤ before := by omega

-- The containing half is either the original center child or the child
-- from the last ordinary bisection of a then-largest group.
theorem sixth (now parent sub : Nat) (hasTwo : 2 ≤ parent)
    (largest : now ≤ 2*parent) (part : parent ≤ 2*sub+1) : now ≤ 6*sub := by omega

theorem afterNested {a b c : Sizes} (n : nested a b) (d : leaves b c) :
    2*c.x ≤ a.x ∨ 2*c.y ≤ a.y := by
  unfold nested at n
  unfold leaves leavesRow leavesCol at d
  omega

theorem threeDepartures {a b c d : Sizes} (p : leaves a b) (q : leaves b c)
    (r : leaves c d) : 6*d.x ≤ 5*a.x ∨ 6*d.y ≤ 5*a.y := by
  unfold leaves shrinks leavesRow leavesCol at p q r
  omega

#print axioms liftActive
#print axioms preserve
#print axioms sixth
#print axioms afterNested
#print axioms threeDepartures

end GrowingGap
