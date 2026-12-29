import Mathlib.Data.Fintype.Basic

/-! A length-three block carries two independent signed pairs. A remaining
length-two block carries one. Base colour at the start is normalized to 0
by cyclic permutation. -/
namespace VertexRows

abbrev Col := Fin 3
def sign (a b c : Col) : Int :=
  if a = b ∨ b = c ∨ c = a then 0 else if b - a = 1 then 1 else -1
def quad (a b p q : Col) : Int × Int × Int × Int :=
  (sign a p b, sign q b p, sign p a q, sign b q a)
def change (x : Col) (t : Bool) : Col := if t then -x else x
def impulse (x : Col) (t : Bool) : Int := if t then (if x = 1 then 1 else -1) else 0

-- Signs of the two available pairs are determined by the reference
-- colours at their respective sites. No product of the switches appears.
theorem three : ∀ (x y : Col) (p q : Bool), x ≠ 0 → y ≠ 0 →
    let a := change x p
    let b := change y q
    let s := impulse x p
    let t := -impulse y q
    quad 0 x 0 a = (0,-s,0,s) ∧ quad x y a b = (0,0,0,0) ∧
    quad y 0 b 0 = (-t,0,t,0) := by decide

theorem two : ∀ (x y : Col) (p : Bool), y ≠ 0 → (x = 0 ∨ x = -y) →
    let a := if p then -(x+y) else x
    let s := if p then (if (x = 0) = (y = 1) then (1 : Int) else -1) else 0
    quad 0 x 0 a = (0,0,0,0) ∧ quad x y a y = (-s,0,s,0) := by decide

-- The gap width splits into two per triple and one for remainder two.
theorem pieces (s : Nat) :
    (2*s)/3 = 2*(s/3) + (if s%3 = 2 then 1 else 0) := by
  split <;> omega

-- A quota unit can be marked for a terminal pair, leaving no
-- more than one mixed triple in the rest.
theorem balance (p k e : Nat) (he : e ≤ 1) (hp : p ≤ 2*k + e) :
    let i := min p (2*k)
    i/2 + i%2 ≤ k ∧ p-i ≤ e ∧ p = 2*(i/2) + i%2 + (p-i) := by
  dsimp
  omega

theorem forced (a b len : Nat) (h : a+b = 2*len/3)
    (ha : a = 1) (hb : b = 0) : len = 2 := by omega

-- The count of paid steps when trimming t grows by one at each
-- position congruent to 1 modulo three, starting at zero.
theorem trim (t s : Nat) (hs : 0 < s) :
    (t+s+1)/3 - (t+1)/3 ≤ s - (if s = 1 ∧ t%3 = 1 then 0 else 1) := by
  split <;> omega

theorem peak (w l r a b z : Int) (slack : l + r ≥ a + b + 12)
    (h : 2*z ≤ 2*w-l-r+a+b) : z ≤ w-6 := by omega

theorem outer (w len a z : Int) (hw : 576 ≤ w) (size : len ≤ w+18)
    (small : a ≤ 36) (h : 2*z ≤ len+a) : z ≤ w-6 := by omega

#print axioms three
#print axioms two
#print axioms pieces
#print axioms balance
#print axioms forced
#print axioms trim
#print axioms peak
#print axioms outer
end VertexRows
