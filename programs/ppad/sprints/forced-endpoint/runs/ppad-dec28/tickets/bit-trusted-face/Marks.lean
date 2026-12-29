import Std

/- Direct computation of the local tests for arbitrary balanced tiles.
   Ports are represented by 0 for exit, 1 inactive, 2 for entry.
   The lift at the first corner starts at 12, a multiple of three. -/
namespace ShellMarks

abbrev Value := Nat × Nat × Nat

def line (n first base port : Nat) (pos : Nat → Nat × Nat) : List Value :=
  (List.range n).map fun u =>
    let k := min 3 (u + 1 - first)
    ((pos u).1, (pos u).2, base + port*k - k)

def ring (w h j b r t l : Nat) : List Value :=
  line w j 12 b (fun u => (u, 0)) ++
  line h j (9+3*b) r (fun u => (w, u)) ++
  line w (w-j-1) (6+3*(b+r)) t (fun u => (w-u, h)) ++
  line h (h-j-1) (3+3*(b+r+t)) l (fun u => (0, h-u))

def gap (x y : Nat) := x-y+(y-x)

def lab (data : List Value) (x y : Nat) :=
  let ends := data.foldl (fun (a : Nat × Nat) q =>
    let d := max (gap x q.1) (gap y q.2.1)
    (max a.1 q.2.2, min a.2 (q.2.2 + d))) (0, 100)
  min ends.1 ends.2 % 3

def balancedCheck (b r t l : Nat) : Bool :=
  let d := ring 16 16 7 b r t l
  let z := lab d
  !(z 14 7 == 0 && z 16 7 == 2) &&
  !(z 7 14 == 0 && z 7 16 == 2) &&
  ((z 6 4 == 0 && z 6 5 == 0) || (z 6 4 == 1 && z 6 5 == 2)) &&
  z 8 3 == 0

def ports : List (Nat × Nat × Nat × Nat) :=
  (List.range 3).flatMap fun b =>
  (List.range 3).flatMap fun r =>
  (List.range 3).flatMap fun t =>
  (List.range 3).flatMap fun l =>
  if b+r+t+l == 4 then [(b,r,t,l)] else []

set_option maxRecDepth 12000
set_option maxHeartbeats 6000000

theorem balanced : ports.length = 19 ∧
    ports.all (fun (b,r,t,l) => balancedCheck b r t l) = true := by
  decide +kernel

/-- Before entering the central one-port rectangle at its bottom,
    the 6 by 5 rectangle below it exits at the top and has one
    entry, which can be on any of the three other sides. -/
def finalCheck (b r l : Nat) : Bool :=
  let z := lab (ring 6 5 2 b r 0 l)
  z 1 4 == 1 && z 1 5 == 0 && z 3 3 == 2

theorem finalTurn :
    (finalCheck 2 1 1 && finalCheck 1 2 1 && finalCheck 1 1 2) = true := by
  decide +kernel

#print axioms balanced
#print axioms finalTurn
end ShellMarks
