import Std

/-! The selector and cofactor calculations in counterexample.md.
In one vertical pair the symbols u0,u1,v0,v1 denote the existence of
a selected port with that matching bit at the corresponding endpoint. -/

namespace BankErrors

def clash (u0 u1 v0 v1 : Bool) := (u0 || v0) && (u1 || v1)

theorem local_cover (u0 u1 v0 v1 : Bool) (ok : clash u0 u1 v0 v1 = false) :
    ((u0 || v1) && (v0 || u1)) = ((u0 || u1) && (v0 || v1)) := by
  cases u0 <;> cases u1 <;> cases v0 <;> cases v1 <;> simp [clash] at *

-- g=false represents the slot for layer zero and g=true that for layer one.
def slot (layer vertical : Bool) := xor layer vertical

theorem vertical (layer vertical : Bool) :
    slot layer vertical = slot (!layer) (!vertical) := by
  cases layer <;> cases vertical <;> rfl

theorem horizontal (layer : Bool) : slot layer false = layer := by
  cases layer <;> rfl

theorem lost (layer : Bool) :
    slot layer false ≠ slot layer true ∧
    clash true true false false = true := by
  cases layer <;> decide

structure Data where
  x₀ : Bool
  x₁ : Bool
  y : Bool

def h (x : Data) := x.x₀ || (x.y && x.x₁)
def low (x : Data) := x.y && (x.x₀ || x.x₁)
def H (x : Data) (z : Bool) := (z && (x.x₀ || x.y)) || low x
def K (x : Data) (z : Bool) := (z && x.x₀) || low x
def join (x a : Data) : Data := ⟨x.x₀ || a.x₀, x.x₁ || a.x₁, x.y || a.y⟩
def full (a : Data) := a.x₀ && a.x₁ && a.y

theorem seed (x : Data) : H x (!x.y) = h x ∧ K x true = h x ∧
    H x false = low x ∧ K x false = low x := by
  rcases x with ⟨a,b,c⟩
  cases a <;> cases b <;> cases c <;> decide

def route (x a : Data) (t r s u z : Bool) :=
  t && ((r && full a && H x z) || (s && H (join x a) z) || (u && K (join x a) z))

def guard (x a : Data) (t s : Bool) := x.y || (t && s && a.y)

-- p tests original occupancy, r the new two slot groups. s and u may
-- both hold on a word with several conflicts.
theorem split (x a : Data) (t p r s u z : Bool)
    (clean : (s || u) = false → r = p) :
    route x a t r s u z =
    (if (s || u) then t && (if s then H (join x a) z else K (join x a) z)
     else t && (p && full a && H x z)) := by
  cases s <;> cases u
  · simp [route, clean rfl]
  all_goals
    rcases a with ⟨a₀,a₁,b⟩
    rcases x with ⟨v,w,y⟩
    cases a₀ <;> cases a₁ <;> cases b <;> cases z <;>
      simp [route, full, H, K, low, join] <;>
      cases v <;> cases w <;> cases y <;> simp

theorem unchangedLow (x a : Data) (t p r s u : Bool)
    (clean : (s || u) = false → r = p) :
    route x a t r s u false =
    (t && ((p && full a) || (s || u)) && low (if (s || u) then join x a else x)) := by
  rw [split x a t p r s u false clean]
  cases s <;> cases u <;> simp [H, K, Bool.and_assoc]

theorem exact (x a : Data) (t p r s u : Bool)
    (clean : (s || u) = false → r = p) :
    route x a t r s u (!(guard x a t s)) =
    (t && ((p && full a) || (s || u)) && h (if (s || u) then join x a else x)) := by
  rw [split x a t p r s u _ clean]
  cases t <;> cases s <;> cases u <;> simp [guard, Bool.and_assoc, (seed x).1]
  all_goals
    rcases x with ⟨v,w,y⟩
    rcases a with ⟨b,c,d⟩
    cases y <;> cases d <;> simp [H, K, low, join, h] <;>
      cases v <;> cases w <;> cases b <;> cases c <;> rfl

theorem isolated (r s u : Bool) :
    route ⟨false,false,false⟩ ⟨false,false,true⟩ true r s u true = s ∧
    route ⟨false,false,false⟩ ⟨false,false,true⟩ true r s u (!s) = false := by
  cases s <;> cases u <;> simp [route,H,K,low,join,full] at *

#print axioms local_cover
#print axioms vertical
#print axioms horizontal
#print axioms lost
#print axioms seed
#print axioms split
#print axioms unchangedLow
#print axioms exact
#print axioms isolated

end BankErrors
