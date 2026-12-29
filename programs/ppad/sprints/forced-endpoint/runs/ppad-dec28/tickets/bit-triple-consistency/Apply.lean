import Balance

/-! Interface to the pinned three-vertex calculation. Every entry in
Tests is a response on an actual triple. No singleton or two-word
response occurs in these statements. -/
namespace TripleAgreement
open CommonScores

def bit (b : Bool) : ℤ := if b then 1 else 0

theorem bit_range (b : Bool) : 0 ≤ bit b ∧ bit b ≤ 1 := by
  cases b <;> decide

-- The two possible companions are numbered false and true, in word order.
structure Tests where
  a : Bool
  p : Bool → Bool
  q : Bool → Bool

def edge (u v i : Bool) := if i then v else u

def Quiet (t : Tests) (u v : Bool) :=
  u = false → v = false →
    t.a = t.p false ∧ t.p false = t.p true ∧ t.q false = t.q true

def fromSide (t : Tests) (i : Bool) : Mark :=
  ⟨bit t.a, bit (t.p i), bit (t.q i), bit_range _, bit_range _, bit_range _⟩

-- If the first companion was discovered, use the other one. Otherwise
-- use the first. When both were found the last two fields are immaterial.
theorem unseen (t : Tests) (u v i : Bool) (h : Quiet t u v)
    (miss : edge u v i = false) : fromSide t u = fromSide t i := by
  cases u <;> cases v <;> cases i <;> simp [edge] at miss ⊢
  obtain ⟨_, a, b⟩ := h rfl rfl
  simp [fromSide,a,b]

theorem silent (t : Tests) (u v : Bool) (h : Quiet t u v)
    (a : u = false) (b : v = false) :
    (fromSide t u).a = (fromSide t u).b := by
  simp [fromSide, a, (h a b).1]

def Linked (t s : Tests) (i j : Bool) :=
  t.p i ≠ s.q j ∧ s.p j ≠ t.q i

theorem complement {a b : Bool} (h : a ≠ b) : bit a + bit b = 1 := by
  cases a <;> cases b <;> first | rfl | contradiction

theorem apart (t s : Tests) (u v w p i j : Bool)
    (ht : Quiet t u v) (hs : Quiet s w p) (link : Linked t s i j)
    (a : edge u v i = false) (b : edge w p j = false) :
    Apart (fromSide t u) (fromSide s w) := by
  rw [unseen t u v i ht a, unseen s w p j hs b]
  exact ⟨complement link.1, complement link.2⟩

-- The score of a tail uses the unseen companion at the tail, but
-- can use the *known* tail as the side at the silent vertex.
theorem visible_tail (t s : Tests) (u v w p i j : Bool)
    (ht : Quiet t u v) (hs : Quiet s w p)
    (miss : edge u v i = false) (a : w = false) (b : p = false) :
    tailScore (fromSide t u) (fromSide s w) =
      tailScore (fromSide t i) (fromSide s j) := by
  rw [unseen t u v i ht miss, unseen s w p j hs (by simp [edge,a,b])]

theorem summed (X Y Z : Tests) (u v w p q r : Bool)
    (one : bit X.a + bit Y.a + bit Z.a = 1)
    (hx : Quiet X u v) (hy : Quiet Y w p) (hz : Quiet Z q r)
    (xy : Linked X Y false false)
    (xz : Linked X Z true false)
    (yz : Linked Y Z true true) :
    let x := fromSide X u
    let y := fromSide Y w
    let z := fromSide Z q
    let t := total x y z u v w p q r
    let f := full u v p r
    let g := full w p v q
    let k := full q r u w
    adjust (row x y z u v w p q r) t f +
    adjust (row y x z w p u v r q) t (!f && g) +
    adjust (row z x y q r v u p w) t (!f && !g && k) = 1 := by
  exact balance _ _ _ u v w p q r one
    (silent X u v hx) (silent Y w p hy) (silent Z q r hz)
    (apart X Y u v w p false false hx hy xy)
    (apart X Z u v q r true false hx hz xz)
    (apart Y Z w p q r true true hy hz yz)

#print axioms unseen
#print axioms silent
#print axioms apart
#print axioms visible_tail
#print axioms summed
end TripleAgreement
