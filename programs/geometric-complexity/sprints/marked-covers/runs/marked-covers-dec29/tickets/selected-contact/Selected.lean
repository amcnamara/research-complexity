import Std

namespace Selected

structure Move (D : Type) where
  go : D → D
  back : D → D
  undo : ∀ x, back (go x) = x
  redo : ∀ x, go (back x) = x

variable {D C : Type}

def rev (p : Move D) : Move D := ⟨p.back, p.go, p.redo, p.undo⟩

-- Travel from left to right along the path.
def follow (p q : Move D) : Move D where
  go x := q.go (p.go x)
  back y := p.back (q.back y)
  undo x := by rw [q.undo, p.undo]
  redo y := by rw [p.redo, q.redo]

def based (left step right : Move D) : Move D :=
  follow (follow left step) (rev right)

structure Route (D : Type) where
  left : Move D
  right : Move D
  pre : Move D
  step : Move D
  post : Move D
  reverse : Bool

def whole (r : Route D) : Move D :=
  based r.left (follow (follow r.pre r.step) r.post) r.right

-- The paths to the two ends of the missing step approach from opposite sides.
def gap (r : Route D) : Move D :=
  based (follow r.left r.pre) r.step (follow r.right (rev r.post))

def measured (r : Route D) : Move D :=
  if r.reverse then rev (gap r) else gap r

theorem gap_transport (r : Route D) : gap r = whole r := by
  rfl

theorem injective (p : Move D) {x y : D} (h : p.go x = p.go y) : x = y := by
  have a := congrArg p.back h
  simpa only [p.undo] using a

variable [DecidableEq D]

def hit (p : Move D) (i j : D) : Int := if p.go i = j then 1 else 0
def lap (p : Move D) (i j : D) : Int :=
  (if i = j then 2 else 0) - hit p i j - hit p j i

theorem reverse_hit (p : Move D) (i j : D) : hit (rev p) i j = hit p j i := by
  have h : p.back i = j ↔ p.go j = i := by
    constructor
    · intro b
      rw [← b, p.redo]
    · intro b
      rw [← b, p.undo]
  simp only [hit, rev, h]

theorem reverse_lap (p : Move D) (i j : D) : lap (rev p) i j = lap p i j := by
  simp only [lap, reverse_hit]
  omega

theorem relabel_lap (p q u : Move D)
    (h : ∀ x, p.go (u.go x) = u.go (q.go x)) (i j : D) :
    lap p (u.go i) (u.go j) = lap q i j := by
  have eq (a b : D) : u.go a = u.go b ↔ a = b := ⟨injective u, congrArg u.go⟩
  simp only [lap, hit, h, eq]

-- The signed mixed linking at this ball multiplies P + P^t - 2I.
def ball (ell : Int) (p : Move D) (i j : D) : Int :=
  ell * (hit p i j + hit p j i - (if i = j then 2 else 0))

theorem selected_ball (r : Route D) (p u : Move D) (w : Int)
    (h : ∀ x, (whole r).go (u.go x) = u.go (p.go x)) (i j : D) :
    ball (-w) (measured r) (u.go i) (u.go j) = w * lap p i j := by
  have f : lap (measured r) (u.go i) (u.go j) = lap p i j := by
    unfold measured
    split <;> simp only [reverse_lap, gap_transport, relabel_lap _ _ u h]
  rw [← f]
  unfold ball lap
  rw [Int.neg_mul, ← Int.mul_neg]
  congr 1
  omega

theorem all_chords (chords : List C) (r : C → Route D) (p : C → Move D)
    (u : Move D) (w : C → Int)
    (h : ∀ c x, (whole (r c)).go (u.go x) = u.go ((p c).go x)) (i j : D) :
    (chords.map (fun c => ball (-(w c)) (measured (r c)) (u.go i) (u.go j))).sum =
      (chords.map (fun c => w c * lap (p c) i j)).sum := by
  have each (c : C) := selected_ball (r c) (p c) u (w c) (h c) i j
  simp only [each]

-- One transposition block. Column 1 += column 2, row 2 -= row 1,
-- then column 2 += k times column 1 using the updated entries.
structure Block where
  a : Int
  b : Int
  c : Int
  d : Int

def addSecond (m : Block) : Block := ⟨m.a + m.b, m.b, m.c + m.d, m.d⟩
def subFirstRow (m : Block) : Block := ⟨m.a, m.b, m.c - m.a, m.d - m.b⟩
def addFirst (m : Block) (k : Int) : Block := ⟨m.a, m.b + k*m.a, m.c, m.d + k*m.c⟩
def block (k : Int) : Block := ⟨1+k, -k, -k, 1+k⟩

theorem reduction (k : Int) :
    addFirst (subFirstRow (addSecond (block k))) k = ⟨1, 0, 0, 1+2*k⟩ := by
  have a : 1+k + -k = 1 := by omega
  have b : -k + (1+k) = 1 := by omega
  simp only [addFirst, subFirstRow, addSecond, block, a, b, Int.sub_self,
    Int.mul_one, Int.mul_zero]
  congr 1 <;> omega

theorem signed_size (q a b : Int) (hq : q ≠ 0)
    (same : (1+4*q*a).natAbs = (1+4*q*b).natAbs) : a = b := by
  apply Int.eq_of_mul_eq_mul_left hq
  rw [Int.mul_assoc, Int.mul_assoc 4 q b, Int.natAbs_eq_natAbs_iff] at same
  omega

#print axioms gap_transport
#print axioms reverse_lap
#print axioms all_chords
#print axioms reduction
#print axioms signed_size

end Selected
