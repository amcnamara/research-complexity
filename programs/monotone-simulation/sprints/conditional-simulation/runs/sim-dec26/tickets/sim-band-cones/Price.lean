import Std

namespace Price

/-- Missing padding pairs, gadget conflicts and flags at zero. -/
theorem upperRoom (u b s l w k conflict : Nat)
    (half : u ≤ 2*b) (half' : 2*b ≤ u+1)
    (room : 10*(s+1) ≤ u) (low : s ≤ l) (high : l ≤ 3*s)
    (verts : w+l+1 = u) (classes : k+s+1 = b) (degree : conflict ≤ 2*l) :
    k ≤ w ∧ w ≤ 3*k ∧
    max (w-k) (2*w-3*k) + conflict + l ≤ (2*u+3-3*b) + 10*s := by omega

/-- Convert strict weight steps to monotone extra padding. -/
theorem steps (x y i c : Nat) (h : x < y) :
    x-i-c ≤ y-(i+1)-c := by omega

theorem wire (x i c d : Nat) (h1 : i+c ≤ x) (h2 : x ≤ d) :
    c+i+(x-i-c) = x ∧ x-i-c ≤ d-c := by omega

theorem clique (b k s a g : Nat) (split : k+s+1 = b)
    (target : b ≤ a+g) (pad : a ≤ k) (gadget : g ≤ s+1) :
    g = s+1 ∧ a = k := by omega

theorem count (x y z n : Nat) (partition : x+y+z = n) (s u l : Nat)
    (left : x ≤ 2*s*u) (right : z ≤ 10*s) (mid : y ≤ l) (slots : l ≤ 3*s) :
    n ≤ 2*s*u + 13*s := by omega

#print axioms upperRoom
#print axioms steps
#print axioms wire
#print axioms clique
#print axioms count
end Price
