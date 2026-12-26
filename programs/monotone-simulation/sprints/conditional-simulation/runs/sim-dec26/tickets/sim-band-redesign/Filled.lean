import Std

namespace FilledRanks

/- Relative addresses omit the common contribution of all other cells.
   k indexes a fully occupied interior address D+k+C. -/
theorem window (C D G z k : Nat) (wide : 2*C+1 < D)
    (left : D ≤ z) (right : z < G)
    (lo : z-D+C+1 ≤ k) (hi : k < z-C) :
    k+C < G ∧ z+C < D+k ∧ D+k+C < D+z := by omega

theorem width (C D z : Nat) (wide : 2*C+1 < D) (left : D ≤ z) :
    z-C-(z-D+C+1) = D-2*C-1 := by omega

theorem preimage (C D z k : Nat) (wide : 2*C+1 < D)
    (left : D ≤ z) (lo : z-D+C+1 ≤ k) (hi : k < z-C) :
    k+C+1 ≤ z ∧ z < k+C+1+(D-2*C-1) := by omega

theorem witness (C D G k r : Nat) (bound : k+C < G) (small : r ≤ C) :
    k+C-r < G ∧ D+(k+C-r)+r = D+k+C := by omega

/- True on a chain of retained two-label addresses, even with missing
   stretches. The last one need not pay a descent. -/
def separated : Nat → List Nat → Nat → Prop
  | l, [], r => l ≤ r
  | l, [x], r => l ≤ x ∧ x ≤ r
  | l, x :: y :: ys, r => l ≤ x ∧ x < y ∧ separated y (y::ys) r

theorem count (l r : Nat) (xs : List Nat) (good : separated l xs r) :
    l+xs.length ≤ r+1 := by
  induction xs generalizing l with
  | nil => have h : l ≤ r := good; simp; omega
  | cons x xs ih =>
    cases xs with
    | nil =>
      simp only [separated] at good
      simp
      omega
    | cons y ys =>
      simp only [separated] at good
      have p := ih y good.2.2
      simp only [List.length_cons] at p ⊢
      omega

/- A suffix which separates two labels can be charged at only
   2*h+1 possible counter values when the weight span is h. -/
theorem cutDistance (D l h k k' t y z y' z' : Nat)
    (a : l ≤ y) (b : z ≤ l+h) (c : l ≤ y') (d : z' ≤ l+h)
    (p : 2*(D+k+2*y)+1 < t) (q : t ≤ 2*(D+k+2*z+1))
    (u : 2*(D+k'+2*y')+1 < t) (v : t ≤ 2*(D+k'+2*z'+1)) :
    k ≤ k'+2*h ∧ k' ≤ k+2*h := by omega

/- Loss in the endpoint comparison with an arbitrary extra term.
   The offset cancels, as does all but its change on the extra term. -/
theorem loss (s e A B U V d missing : Int)
    (keep : s+d ≤ e+1+missing)
    (ends : 4*U+4*(e+B) ≤ 4*V+4*(s+A)+1) :
    4*d ≤ 4*(V-U)+4*(A-B)+4*missing+5 := by omega

#print axioms window
#print axioms width
#print axioms preimage
#print axioms witness
#print axioms count
#print axioms cutDistance
#print axioms loss
end FilledRanks
