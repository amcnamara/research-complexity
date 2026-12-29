import Std

/-! Finite local geometry in positive.md. The cells are the four leads
    (i,j,k,l), in row order. Two observed times are S apart. -/
namespace FourCorners

set_option synthInstance.maxSize 4096
set_option maxRecDepth 4096

inductive Side where
  | right | left | top | bottom
deriving DecidableEq

open Side

structure Matrix where
  a : Bool
  b : Bool
  c : Bool
  f : Bool
deriving DecidableEq

def eval (x : Matrix) := (x.a || x.b) && (x.c || x.f)
def loss : Side → Bool
  | right | left => true
  | top | bottom => false

def shape : Side → Matrix
  | right  => ⟨false,true,false,true⟩
  | left   => ⟨true,false,true,false⟩
  | top    => ⟨false,false,true,true⟩
  | bottom => ⟨true,true,false,false⟩

-- Offset w to the sibling, applied to an arbitrary matrix at the center.
-- Unshared bits of the displaced matrix are x,y.
def move (center : Matrix) (x y : Bool) : Side → Matrix
  | right  => ⟨x,center.a,y,center.c⟩
  | left   => ⟨center.b,x,center.f,y⟩
  | top    => ⟨center.c,center.f,x,y⟩
  | bottom => ⟨x,y,center.a,center.b⟩

-- The bits singled out by the table for the positive shift d or e
-- and the complementary distance S-d or S-e.
def near : Side → Bool
  | right | top => true
  | left | bottom => false

-- At w positive the old sibling value is known. At w negative the
-- new value is known. These bits both equal the new center value.
def positive : Side → Bool
  | left | top => true
  | right | bottom => false

theorem direct (p : Side) :
    (if positive p then near p else !(near p)) = !(loss p) := by
  cases p <;> rfl

-- If the sibling changes, it must itself be one of the four shapes.
-- With a negative offset a loss on the left or a gain on top there
-- additionally prescribes the old bit at the center.
def compatible (p q : Side) : Bool :=
  match p,q with
  | right, left | bottom, top => near q == loss p
  | _, _ => true

theorem no_sibling_change :
    ∀ (p q : Side) (x y : Bool),
      move (shape p) x y p = shape q → compatible p q = true →
      (if positive p then loss q else !(loss q)) = !(loss p) → False := by
  intro p q x y
  cases p <;> cases q <;> cases x <;> cases y <;> decide

-- At w, the opposite orientation would demand the other old bit.
theorem orientation :
    ∀ (p q : Side) (x y : Bool), loss p = loss q →
      (if positive p then near q else eval (move (shape q) x y p)) = !(loss p) →
      q = p := by
  intro p q x y
  cases p <;> cases q <;> cases x <;> cases y <;> decide

def children (m : Matrix) : Side → Bool × Bool
  | right  => (m.b,m.f)
  | left   => (m.a,m.c)
  | top    => (m.a,m.b)
  | bottom => (m.c,m.f)

-- For a change at t, an old supporting child changes as well.
theorem forward (a b c f : Bool) (p : Side) :
    let m := Matrix.mk a b c f
    eval m = !(loss p) →
    (children m p).1 = !(loss p) ∨ (children m p).2 = !(loss p) := by
  cases p <;> cases a <;> cases b <;> cases c <;> cases f <;> decide

-- At each intermediate corner, the far corner together with its
-- sibling occupies the indicated row or column.
def pairs (m : Matrix) (p : Side) : (Bool × Bool) × (Bool × Bool) :=
  if loss p then ((m.a,m.b),(m.c,m.f)) else ((m.a,m.c),(m.b,m.f))

theorem through_square (a b c f : Bool) (p : Side) :
    let m := Matrix.mk a b c f
    let force := (!(loss p),!(loss p))
    (pairs m p).1 = force ∨ (pairs m p).2 = force → eval m = !(loss p) := by
  cases p <;> cases a <;> cases b <;> cases c <;> cases f <;> decide

#print axioms direct
#print axioms no_sibling_change
#print axioms orientation
#print axioms forward
#print axioms through_square
end FourCorners
