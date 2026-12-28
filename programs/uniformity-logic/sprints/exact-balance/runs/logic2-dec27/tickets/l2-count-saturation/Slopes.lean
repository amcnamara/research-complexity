import Std

/- Check the two infinite graph types at each of the relevant slopes.
   false chooses the left fibre. The arguments s,t represent slope s/t. -/
namespace Saturation
abbrev Vertex := Bool × Int
abbrev Graph := Vertex → List Vertex

def triple (s t : Int) : Graph := fun (b,x) =>
  let d : Int := if b then -1 else 1
  [(!b,x), (!b,x+d*t), (!b,x+d*s)]

def matched (s t : Int) : Graph := fun (b,x) =>
  let step := if b then s else t
  [(!b,x), (b,x+step), (b,x-step)]

def nextLayer (g : Graph) (seen front : List Vertex) : List Vertex :=
  ((front.flatMap g).filter fun p => !seen.contains p).eraseDups

def bits (g : Graph) (b : Bool) : Bool × Bool :=
  let r : Vertex := (b,0)
  let a := g r
  let k := r :: a
  let l := nextLayer g k a
  let c := nextLayer g (k ++ l) l
  let d := nextLayer g (k ++ l ++ c) c
  let wins := d.filter fun x => (g x).all (fun y => c.contains y)
  let easy := wins.any fun x => a.any fun u =>
    let z := (g u).flatMap g
    (g x).all fun y => z.contains y
  (!wins.isEmpty, easy)

def cases : List (Int × Int) :=
  ((List.range 8).flatMap fun t => (List.range 8).flatMap fun s =>
    if 0 < t ∧ 0 < s ∧ t+s ≤ 8 ∧ Nat.gcd s t = 1 then
      [(Int.ofNat s, Int.ofNat t), (-Int.ofNat s, Int.ofNat t)]
    else []) ++ [(9,1)]

def missed (f : Int → Int → Graph) (p : Int × Int) : Bool :=
  bits (f p.1 p.2) false == (true,false) && bits (f p.1 p.2) true == (true,false)

def anyFull (f : Int → Int → Graph) (p : Int × Int) : Bool :=
  (bits (f p.1 p.2) false).1 && (bits (f p.1 p.2) true).1

def legal : List (Int × Int) := cases.filter fun p => p.1 != p.2

set_option maxRecDepth 8000
set_option maxHeartbeats 64000000

def six : List (Int × Int) := [(-3,1),(4,1),(-1,3),(4,3),(1,4),(3,4)]

theorem triples : legal.filter (anyFull triple) = six := by
  decide +kernel
theorem loseBoth : legal.filter (missed triple) = six := by
  decide +kernel
theorem noMatched : cases.filter (anyFull matched) = [] := by
  decide +kernel
theorem sizes : cases.length = 43 ∧ legal.length = 42 := by
  decide +kernel
#print axioms triples
#print axioms loseBoth
#print axioms noMatched
#print axioms sizes
end Saturation
