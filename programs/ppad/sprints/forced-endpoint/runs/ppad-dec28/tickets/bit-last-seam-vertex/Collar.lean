import Mathlib.Data.Int.Basic
namespace SeamCollar

def radius (a x y : ℤ) := min x (min y (4*a-y))
def line (a x y : ℤ) := y+(x+1)/2-3*a-1
def left (a x y : ℤ) := min (radius a x y) (max (-(radius a x y)) (line a x y))
def seam (a y : ℤ) := min (4*a-y) (max (-y) (y-2*a-1))

theorem star (a x y : ℤ) (ha : 10 ≤ a)
    (hx : 1 ≤ x ∧ x ≤ 2*a-2) (hy : 3*a-x ≤ y ∧ y ≤ 3*a+1) :
    left a x y = line a x y := by
  unfold left radius line
  omega

theorem tail (a x y : ℤ) (ha : 10 ≤ a)
    (hx : 2*a-1 ≤ x ∧ x ≤ 2*a) (hy : 0 ≤ y ∧ y ≤ 4*a) :
    left a x y = seam a y := by
  unfold left radius line seam
  omega

def sgn (a b c : ℤ) : ℤ :=
  if a%3 = b%3 ∨ b%3 = c%3 ∨ a%3 = c%3 then 0 else
    if (b-a)%3 = 1 then 1 else -1

-- A switch at the right vertex (x+1,j). Normalize by its old colour.
-- The other inputs are left j, left j+1, right j-1, right j+1.
def incident (s l u p q : ℤ) :=
  (sgn s l p, sgn l s u, sgn q u s)

-- Last two strips before arrival. The cell below both sites has only
-- its upper face able to see the lower switch.
def cell (l r : ℤ → ℤ) (y : ℤ) :=
  (sgn (l y) (r y) (l (y+1)), sgn (r (y+1)) (l (y+1)) (r y))

-- k is the first site. top and low mean k=3a and k=a+2, respectively.
def near (penult top low : Bool) (d y : ℤ) :=
  let l := fun t => (if !penult && top && t == 1 then 0 else t) -
    (if t = 0 then (if penult then 1 else 2) else 0)
  let r := fun t => (if top && t == 1 then 0 else
    if !penult && low && t == -2 then -1 else t) + (if penult then 1 else 0) -
    (if t = -d then (if penult || (top && d == 0) then 2 else 1) else 0)
  cell l r y

theorem finalSteps (p t b : Bool) (d y : ℤ)
    (hd : d = 0 ∨ d = 1) (hy : -2 ≤ y ∧ y ≤ 0) :
    near p t b d y = (0,0) := by
  have h : y = -2 ∨ y = -1 ∨ y = 0 := by omega
  cases p <;> cases t <;> cases b <;> rcases hd with rfl|rfl <;>
    rcases h with rfl|rfl|rfl <;> decide

-- Ending with a left switch against the repeated base. Here p,q are
-- left j-1 and j+1, r is right j-1, and right j is zero.
def halt (s p q r : ℤ) :=
  (sgn p r s, sgn 0 s r, sgn s 0 q)

theorem stops :
    halt (-2) (-1) 1 (-1) = (0,1,0) ∧
    halt (-2) (-1) 0 (-1) = (0,1,0) ∧
    halt (-1) (-1) 1 (-1) = (0,0,1) ∧
    halt (-1) 0 1 0 = (0,0,1) := by decide

theorem bottom :
    incident 2 0 (-1) 1 (-1) = (1,0,0) ∧
    incident 2 0 0 1 0 = (1,0,0) ∧
    incident 2 0 0 1 (-1) = (1,0,0) ∧
    incident 2 0 (-1) 1 0 = (1,0,0) := by decide

theorem upper :
    incident 1 0 (-1) 1 (-1) = (0,1,0) ∧
    incident 1 0 (-1) 0 (-1) = (0,1,0) ∧
    incident 1 0 (-1) (-2) (-1) = (0,1,0) := by decide

def pair (a i j y : ℤ) :=
  seam a y - (if y < i then 0 else if y = i then (if i = 3*a then 2 else 1)
              else 3) +
    (if y < j then 0 else if y = j then (if j ≤ a then 2 else 1) else 3)
def bound (a y : ℤ) :=
  if y ≤ a then y else if y ≥ 3*a+1 then 4*a-y else
  if y = a+1 then a+1 else if y = 3*a then a else max (seam a y) (-(seam a y))+3

set_option maxHeartbeats 1200000 in
theorem clearance (a i j y : ℤ) (ha : 10 ≤ a)
    (hi : a+1 ≤ i ∧ i ≤ 3*a) (hj : (1 ≤ j ∧ j ≤ a) ∨ (3*a+1 ≤ j ∧ j < 4*a))
    (hy : 0 ≤ y ∧ y ≤ 4*a) :
    max (seam a y) (-(seam a y)) ≤ bound a y ∧ max (pair a i j y) (-(pair a i j y)) ≤ bound a y ∧
    bound a y ≤ a+2 := by
  unfold bound pair seam
  split_ifs <;> omega

#print axioms star
#print axioms tail
#print axioms finalSteps
#print axioms stops
#print axioms bottom
#print axioms upper
#print axioms clearance
end SeamCollar
