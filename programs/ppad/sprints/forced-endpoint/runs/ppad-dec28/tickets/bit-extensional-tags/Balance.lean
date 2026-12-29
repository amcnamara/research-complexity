import Mathlib.Data.Int.Basic
import Mathlib.Tactic.ByContra

/-! Scores in a three-word discovery graph. The bits are written as
integers so that both the signed sum and its range can be checked. -/
namespace CommonScores

structure Mark where
  a : ℤ  -- pick in the full ordinary triple
  b : ℤ  -- pick of a singleton
  d : ℤ  -- OR on the two copies
  ha : 0 ≤ a ∧ a ≤ 1
  hb : 0 ≤ b ∧ b ≤ 1
  hd : 0 ≤ d ∧ d ≤ 1

def Apart (x y : Mark) := x.b + y.d = 1 ∧ y.b + x.d = 1

def tailScore (x z : Mark) : ℤ :=
  if z.b = 0 then
    if z.d = 0 then x.b + x.d - 1 else 1 - 2*x.a
  else
    if z.d = 0 then 0 else 1 - x.b - x.d

theorem small (x z : Mark) : -1 ≤ tailScore x z ∧ tailScore x z ≤ 1 := by
  have := x.ha
  have := x.hb
  have := x.hd
  unfold tailScore
  split <;> split <;> omega

-- No three isolated vertices. The condition that forces a common
-- singleton bit is applied to both orders of every pair.
theorem isolated (x y z : Mark) (one : x.a + y.a + z.a = 1)
    (sx : x.a = x.b) (sy : y.a = y.b) (sz : z.a = z.b)
    (xy : Apart x y) (xz : Apart x z) (yz : Apart y z) : False := by
  unfold Apart at *
  omega

-- The two edges into z. Only z has to be silent.
theorem wedge (x y z : Mark) (one : x.a + y.a + z.a = 1)
    (sz : z.a = z.b) (xy : Apart x y) :
    tailScore x z + tailScore y z = 0 := by
  unfold Apart at xy
  unfold tailScore
  split <;> split <;> omega

-- Only x sees z, while y sees and is seen by nobody.
theorem lone (x y z : Mark) (one : x.a + y.a + z.a = 1)
    (sy : y.a = y.b) (sz : z.a = z.b)
    (xy : Apart x y) (zy : Apart z y) : tailScore x z = -1 := by
  have := x.ha
  have := z.hd
  have := z.hb
  unfold Apart at *
  unfold tailScore
  split <;> split <;> omega

-- For the row of x, u and v are the outgoing bits to y and z.
-- yz and zy are the two possible continuations.
def full (u v yz zy : Bool) := (u && v) || (u && yz) || (v && zy)

-- Arguments are in the order xy xz yx yz zx zy. A full observer's
-- preliminary contribution is zero until the last balancing step.
def row (x y z : Mark) (u v w p q r : Bool) : ℤ :=
  if full u v p r then 0
  else if u then (if w then 0 else tailScore x y)
  else if v then (if q then 0 else tailScore x z)
  else 1

def total (x y z : Mark) (u v w p q r : Bool) :=
  row x y z u v w p q r + row y x z w p u v r q + row z x y q r v u p w

def anyFull (u v w p q r : Bool) :=
  full u v p r || full w p v q || full q r u w

set_option maxHeartbeats 900000 in
theorem residual (x y z : Mark) (u v w p q r : Bool)
    (h : anyFull u v w p q r = true) :
    -1 ≤ 1 - total x y z u v w p q r ∧ 1 - total x y z u v w p q r ≤ 1 := by
  have := small x y
  have := small x z
  have := small y x
  have := small y z
  have := small z x
  have := small z y
  cases u <;> cases v <;> cases w <;> cases p <;> cases q <;> cases r <;>
    simp [anyFull, full, total, row] at h ⊢ <;> omega

theorem row_small (x y z : Mark) (u v w p q r : Bool) :
    -1 ≤ row x y z u v w p q r ∧ row x y z u v w p q r ≤ 1 := by
  have := small x y
  have := small x z
  unfold row
  split_ifs <;> omega

set_option maxHeartbeats 900000 in
theorem partial_sum (x y z : Mark) (u v w p q r : Bool)
    (one : x.a + y.a + z.a = 1)
    (sx : u = false → v = false → x.a = x.b)
    (sy : w = false → p = false → y.a = y.b)
    (sz : q = false → r = false → z.a = z.b)
    (xy : u = false → w = false → Apart x y)
    (xz : v = false → q = false → Apart x z)
    (yz : p = false → r = false → Apart y z)
    (h : anyFull u v w p q r = false) :
    total x y z u v w p q r = 1 := by
  have swap (i j : Mark) (a : Apart i j) : Apart j i := ⟨a.2, a.1⟩
  have bad := isolated x y z one
  have wx := wedge y z x (by omega)
  have wy := wedge x z y (by omega)
  have wz := wedge x y z one
  have e1 := lone x y z one
  have e2 := lone x z y (by omega)
  have e3 := lone y x z (by omega)
  have e4 := lone y z x (by omega)
  have e5 := lone z x y (by omega)
  have e6 := lone z y x (by omega)
  cases u <;> cases v <;> cases w <;> cases p <;> cases q <;> cases r <;>
    simp [anyFull, full, total, row] at h sx sy sz xy xz yz ⊢
  all_goals
    first
    | exact (bad sx sy sz xy xz yz).elim
    | have := wx sx yz; omega
    | have := wy sy xz; omega
    | have := wz sz xy; omega
    | have := e1 sy sz xy (swap _ _ yz); omega
    | have := e2 sz sy xz yz; omega
    | have := e3 sx sz (swap _ _ xy) (swap _ _ xz); omega
    | have := e4 sz sx yz xz; omega
    | have := e5 sx sy (swap _ _ xz) (swap _ _ xy); omega
    | have := e6 sy sx (swap _ _ yz) xy; omega

-- On a triple order the words lexicographically. Only the first full
-- observer takes the residual. Clamping is harmless on that promise.
def adjust (s t : ℤ) (win : Bool) := if win then max (-1) (min 1 (1-t)) else s

theorem adjusted_small (s t : ℤ) (win : Bool) (lo : -1 ≤ s) (hi : s ≤ 1) :
    -1 ≤ adjust s t win ∧ adjust s t win ≤ 1 := by
  unfold adjust
  split <;> omega

theorem balance (x y z : Mark) (u v w p q r : Bool)
    (one : x.a + y.a + z.a = 1)
    (sx : u = false → v = false → x.a = x.b)
    (sy : w = false → p = false → y.a = y.b)
    (sz : q = false → r = false → z.a = z.b)
    (xy : u = false → w = false → Apart x y)
    (xz : v = false → q = false → Apart x z)
    (yz : p = false → r = false → Apart y z) :
    let t := total x y z u v w p q r
    let f := full u v p r
    let g := full w p v q
    let k := full q r u w
    adjust (row x y z u v w p q r) t f +
    adjust (row y x z w p u v r q) t (!f && g) +
    adjust (row z x y q r v u p w) t (!f && !g && k) = 1 := by
  have early := partial_sum x y z u v w p q r one sx sy sz xy xz yz
  have late := residual x y z u v w p q r
  dsimp only
  unfold total at *
  unfold anyFull at early late
  unfold adjust row at *
  cases hf : full u v p r <;> cases hg : full w p v q <;> cases hk : full q r u w <;>
    simp [hf,hg,hk] at early late ⊢ <;> omega

-- Sign and number of equal extra copies for a target s. Use exactly
-- one distinguished old copy in every case.
def copies (old s : ℤ) := 1 + (s-old).natAbs
def extra (old s : ℤ) : ℤ := if old < s then 1 else -1

theorem retain (old s : ℤ) (sign : old = 1 ∨ old = -1) (lo : -1 ≤ s) (hi : s ≤ 1) :
    1 ≤ copies old s ∧ copies old s ≤ 3 ∧
    old + ((copies old s : ℤ) - 1)*extra old s = s := by
  unfold copies extra
  split <;> omega

#print axioms small
#print axioms isolated
#print axioms wedge
#print axioms lone
#print axioms residual
#print axioms row_small
#print axioms partial_sum
#print axioms adjusted_small
#print axioms balance
#print axioms retain
end CommonScores
