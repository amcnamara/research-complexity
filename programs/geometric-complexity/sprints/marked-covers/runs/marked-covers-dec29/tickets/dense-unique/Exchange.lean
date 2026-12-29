import Std

/- The slot labels are arbitrary group elements. A cap with first
   geometric label a has second label a⁻¹. No commutativity is assumed. -/
namespace CapExchange

structure Laws (A : Type) where
  e : A
  op : A → A → A
  inv : A → A
  assoc : ∀ x y z, op (op x y) z = op x (op y z)
  left : ∀ x, op e x = x
  right : ∀ x, op x e = x
  cancel : ∀ x, op x (inv x) = e
  cancel' : ∀ x, op (inv x) x = e
  twice : ∀ x, inv (inv x) = x

variable {A : Type} (g : Laws A)
local infixl:70 " ⋆ " => g.op
local notation "I" => g.inv

def act (x y : A) : A := I y ⋆ x ⋆ y

theorem restore (x y : A) : act g (act g x y) (I y) = x := by
  unfold act
  rw [g.twice, ← g.assoc y, ← g.assoc y, g.cancel, g.left, g.assoc, g.cancel, g.right]

-- A positive letter moves the right label over the left one.
def cross (pos : Bool) (x y : A) : A × A :=
  if pos then (y, act g x y) else (act g y (I x), x)

abbrev Four (A : Type) := A × A × A × A

def middle (pos : Bool) (t : Four A) : Four A :=
  let (a,b,c,d) := t
  let (r,s) := cross g pos b c
  (a,r,s,d)

def sides (pos : Bool) (t : Four A) : Four A :=
  let (a,b,c,d) := t
  let (l,r) := cross g pos a b
  let (u,v) := cross g pos c d
  (l,r,u,v)

def tile (pos : Bool) (t : Four A) : Four A :=
  middle g pos (sides g pos (middle g pos t))

theorem exchange (pos : Bool) (a b : A) :
    tile g pos (a, I a, b, I b) = (b, I b, a, I a) := by
  cases pos <;> simp [tile, middle, sides, cross, restore, g.twice]

-- Reversing the four crossings also works before imposing cup relations.
theorem undo (t : Four A) : tile g false (tile g true t) = t := by
  rcases t with ⟨a,b,c,d⟩
  simp [tile, middle, sides, cross, restore]

def caps : List A → List A
  | [] => []
  | x :: xs => x :: I x :: caps xs

-- Zero-based block indices. In both models absent exchanges are idle.
def move : Nat → List A → List A
  | 0, a :: b :: xs => b :: a :: xs
  | j+1, a :: xs => a :: move j xs
  | _, xs => xs

def applyTile (pos : Bool) : Nat → List A → List A
  | 0, a :: b :: c :: d :: xs =>
      let (u,v,w,t) := tile g pos (a,b,c,d)
      u :: v :: w :: t :: xs
  | j+1, a :: b :: xs => a :: b :: applyTile pos j xs
  | _, xs => xs

theorem step (pos : Bool) (j : Nat) (xs : List A) :
    applyTile g pos j (caps g xs) = caps g (move j xs) := by
  induction j generalizing xs with
  | zero =>
    cases xs with
    | nil => rfl
    | cons a tail =>
      cases tail with
      | nil => rfl
      | cons b rest => simp [caps, applyTile, exchange, move]
  | succ _ ih =>
    cases xs with
    | nil => rfl
    | cons _ _ => simp [caps, applyTile, move, ih]

def run (pos : Bool) : List Nat → List A → List A
  | [], xs => xs
  | j :: js, xs => run pos js (applyTile g pos j xs)

def names : List Nat → List A → List A
  | [], xs => xs
  | j :: js, xs => names js (move j xs)

theorem everyCut (pos : Bool) (js : List Nat) (xs : List A) :
    run g pos js (caps g xs) = caps g (names js xs) := by
  induction js generalizing xs with
  | nil => rfl
  | cons _ _ ih => rw [run, step, ih, names]

theorem back (j : Nat) (xs : List A) : move j (move j xs) = xs := by
  induction j generalizing xs with
  | zero =>
    cases xs with
    | nil => rfl
    | cons a tail => cases tail <;> rfl
  | succ _ ih => cases xs <;> simp [move, ih]

theorem appendNames (us vs : List Nat) (xs : List A) :
    names (us ++ vs) xs = names vs (names us xs) := by
  induction us generalizing xs with
  | nil => rfl
  | cons _ _ ih => simp [names, ih]

theorem reverseSchedule (js : List Nat) (xs : List A) :
    names js.reverse (names js xs) = xs := by
  induction js generalizing xs with
  | nil => rfl
  | cons _ _ ih => simp only [List.reverse_cons, appendNames, names, ih, back]

theorem identity (js : List Nat) (xs : List A) :
    run g false js.reverse (run g true js (caps g xs)) = caps g xs := by
  rw [everyCut, everyCut, reverseSchedule]

#print axioms exchange
#print axioms undo
#print axioms everyCut
#print axioms identity

end CapExchange
