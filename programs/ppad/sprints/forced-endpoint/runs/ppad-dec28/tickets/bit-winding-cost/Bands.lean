import Mathlib.Tactic.Basic

namespace Bands

set_option maxRecDepth 8000
set_option maxHeartbeats 5000000

abbrev Band := Nat × Nat × Nat × Nat × Nat × Nat × Nat × Nat
abbrev Triple := Nat × Nat × Nat

-- Four pairs of coefficients for B+3, B+F+6, W+2 and k+5.
-- The first member in each pair is multiplied by q.
def bands : List Band :=
  [(0,5,2,4,3,0,1,0),(1,1,3,0,3,0,1,0),(1,5,2,4,5,0,1,0),
   (1,1,3,0,5,0,1,0),(0,5,2,4,3,1,1,0),(1,2,3,0,3,1,1,0),
   (1,5,2,4,5,1,1,0),(1,2,3,0,5,1,1,0),(0,4,2,4,3,2,1,0),
   (1,3,3,0,3,2,1,0),(1,4,2,4,5,2,1,0),(1,3,3,0,5,2,1,0),
   (0,4,2,4,3,3,1,0),(1,4,3,0,3,3,1,0),(1,4,2,4,5,3,1,0),
   (1,4,3,0,5,3,1,0),(0,6,2,5,3,0,1,0),(1,2,3,1,3,0,1,0),
   (1,6,2,5,5,0,1,0),(1,2,3,1,5,0,1,0),(0,6,2,5,3,1,1,0),
   (1,2,3,1,3,1,1,0),(1,6,2,5,5,1,1,0),(1,2,3,1,5,1,1,0),
   (0,4,2,5,3,2,1,0),(1,4,3,1,3,2,1,0),(1,4,2,5,5,2,1,0),
   (1,4,3,1,5,2,1,0),(0,4,2,5,3,3,1,0),(1,4,3,1,3,3,1,0),
   (1,4,2,5,5,3,1,0),(1,4,3,1,5,3,1,0),(0,5,3,4,3,0,1,0),
   (1,5,3,4,3,0,1,0),(0,5,3,4,3,1,1,0),(1,6,3,4,3,1,1,0),
   (1,3,3,4,5,2,1,0),(2,4,3,4,5,2,1,0),(1,4,3,4,5,3,1,0),
   (2,4,3,4,5,3,1,0),(1,3,3,4,3,2,1,1),(1,5,3,4,5,1,1,1),
   (1,0,3,4,2,2,0,5),(1,0,3,4,3,2,0,5),(2,0,3,4,3,2,0,5),
   (2,0,3,4,5,2,0,5),(3,0,3,4,5,2,0,5),(3,0,3,4,6,2,0,5),
   (0,6,3,5,3,0,1,0),(1,6,3,5,3,0,1,0),(0,6,3,5,3,1,1,0),
   (1,6,3,5,3,1,1,0),(1,4,3,5,5,2,1,0),(2,4,3,5,5,2,1,0),
   (1,4,3,5,5,3,1,0),(2,4,3,5,5,3,1,0),(1,1,3,5,2,0,0,5),
   (1,1,3,5,3,0,0,5),(3,1,3,5,6,0,0,5),(3,1,3,5,7,0,0,5)]

def small : List Triple :=
  [(1,5,12),(1,5,13),(1,6,12),(1,6,13),(1,9,9),(1,9,12),
   (2,4,11),(2,4,12),(2,4,13),(2,4,18),(2,5,12),(2,5,13),
   (2,8,10),(2,8,11),(2,9,7),(2,9,10),(3,3,12),(3,3,13),
   (3,3,18),(3,3,19),(3,4,12),(3,4,13),(3,4,18),(3,4,19),
   (3,7,10),(3,7,11),(3,8,10),(3,8,11),(4,2,13),(4,2,18),
   (4,2,19),(4,2,20),(4,3,12),(4,3,13),(4,3,18),(4,3,19),
   (4,6,10),(4,6,11),(4,6,12),(4,6,20),(4,7,10),(4,7,11),
   (5,1,18),(5,1,19),(5,2,18),(5,2,19),(5,5,10),(5,5,11),
   (5,5,12),(5,5,21),(5,6,10),(5,6,11),(5,6,20),(5,6,21),
   (6,1,18),(6,1,19),(6,4,11),(6,4,19),(6,4,20),(6,4,21),
   (6,5,10),(6,5,11),(6,5,20),(6,5,21),(7,3,20),(7,3,21),
   (7,4,20),(7,4,21),(8,2,20),(8,2,21),(8,3,20),(8,3,21),
   (9,1,20),(9,1,25),(10,1,23),(10,1,26)]


/-- Multiply a polynomial over the two-element field by (1+X)^n.
    Each monomial is stored at one bit, X has stride s. -/
def times (s : Nat) : Nat → Nat → Nat
  | 0, p => p
  | n+1, p => times s n (p ^^^ (p <<< s))

-- Mixed radices 8,6,4,4,4,8 for low x,y,t followed by high x,y,t.
def row (r : Band) : Nat :=
  let (a,b,c,d,e,f,g,h) := r
  times 1 b (times 8 d (times 48 f
    (times 192 a (times 768 c (times 3072 e (1 <<< (h+192*g)))))))

def fits (r : Band) : Bool :=
  let (a,b,c,d,e,f,g,h) := r
  decide (b+h<8 ∧ d<6 ∧ f<4 ∧ a+g<4 ∧ c<4 ∧ e<8 ∧
    ((g,h)=(0,5) ∨ (g,h)=(1,0) ∨ (g,h)=(1,1)))

/-- Use the value at eight and the coefficient of q in each linear inequality. -/
def check (r : Band) : Bool :=
  let (a,b,c,d,e,f,g,h) := r
  let X := 8*a+b
  let Y := 8*c+d
  let T := 8*e+f
  let K := 8*g+h-5
  decide (3 ≤ X ∧ X+K+4 ≤ Y ∧ a+g ≤ c ∧ Y ≤ 29 ∧ c ≤ 3 ∧
    X+K+36 ≤ T+Y ∧ a+g+4 ≤ e+c ∧ T+1 ≤ X+32 ∧ e ≤ a+4 ∧
    ((34 ≤ T ∧ 4 ≤ e ∧ Y+96 ≤ 3*T+1 ∧ c+12 ≤ 3*e) ∨
      (T<34 ∧ e≤4 ∧ Y+3*T ≤ 106 ∧ c+3*e ≤ 12)))

def singleRight (r : Band) : Bool :=
  let (_,_,_,_,e,f,g,_) := r
  g == 0 && decide (34 ≤ 8*e+f)

theorem constraints : bands.all check = true ∧
    (bands.filter singleRight).length = 5 := by decide

def part (i j l : Nat) (p : Nat) := p <<< (192*i+768*j+3072*l)

def tailMask : Nat := (List.range 4).foldl (fun v t =>
    (List.range 6).foldl (fun v y =>
      v ||| (((1 <<< (6-t-y))-1) <<< (48*t+8*y))) v) 0

def mask : Nat := (List.range 4).foldl (fun v i =>
    (List.range (4-i)).foldl (fun v j =>
      (List.range (4-i-j)).foldl (fun v l =>
        v ||| part i j l (if i+j+l<3 then (1 <<< 192)-1 else tailMask)) v) v) 0

def significant : Nat :=
  part 2 1 0 ((1 <<< 152) + (1 <<< 49) + (1 <<< 50) + (1 <<< 58)) +
  part 3 0 0 ((1 <<< 56) + (1 <<< 152))

theorem sizes : bands.length = 60 ∧ bands.all fits = true := by decide

theorem moments : ((bands.foldl (fun p b => p ^^^ row b) 0) &&& mask) = significant := by
  decide

def legal (r : Triple) : Bool :=
  let (b,f,w) := r
  decide (1 ≤ f ∧ b+f<12 ∧ 15 ≤ w+f ∧ w ≤ b+16 ∧
    ((16 ≤ w ∧ b+f+47 ≤ 3*w) ∨ (w < 16 ∧ b+f+3*w ≤ 46)))

def parity (i j l : Nat) : Bool := small.foldl (fun p r =>
  let (b,f,w) := r
  xor p ((i &&& b == i) && (j &&& f == j) && (l &&& w == l))) false

theorem smallValid : small.length = 76 ∧ small.all legal = true ∧
    (small.filter (fun r => decide (16 ≤ r.2.2))).length % 2 = 1 := by decide

theorem smallTest : ∀ i j l : Fin 13, i.val+j.val+l.val ≤ 12 →
    (l.val%2 = 0 ∨ i.val+j.val ≤ 7) → parity i.val j.val l.val = false := by
  decide

#print axioms constraints
#print axioms sizes
#print axioms moments
#print axioms smallValid
#print axioms smallTest
end Bands
