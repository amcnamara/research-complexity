import Std

namespace Adjacent

variable {V : Type} [DecidableEq V] (S : V → V → Prop) (a b : V)

def exchange (x : V) := if x = a then b else if x = b then a else x

/-- The four unary conditions below mean that x is a, x is b,
    S(x,a), and S(b,x). The source and target names are x and y. -/
def rewired (x y : V) :=
  (S x y ∧ x ≠ a ∧ x ≠ b ∧ y ≠ a ∧ y ≠ b) ∨
  (S x a ∧ y = b) ∨ (x = b ∧ y = a) ∨ (x = a ∧ S b y)

/-- Atomic replacement is exact for every pair, including the diagonal.
    A missing predecessor of a or successor of b needs no special case. -/
theorem substitution (hab : a ≠ b) (ab : S a b) (ba : ¬ S b a)
    (outA : ∀ u, S a u → u = b) (intoB : ∀ u, S u b → u = a)
    (x y : V) :
    rewired S a b x y ↔ S (exchange a b x) (exchange a b y) := by
  have aa : ¬ S a a := fun h => hab (outA a h)
  have bb : ¬ S b b := fun h => hab (intoB b h).symm
  by_cases xa : x = a
  · subst x
    by_cases ya : y = a
    · subst y
      simp [rewired, exchange, hab, aa, bb, ba]
    by_cases yb : y = b
    · subst y
      simp [rewired, exchange, hab, Ne.symm hab, aa, bb, ba]
    simp [rewired, exchange, hab, ya, yb]
  by_cases xb : x = b
  · subst x
    by_cases ya : y = a
    · subst y
      simp [rewired, exchange, Ne.symm hab, ab]
    by_cases yb : y = b
    · subst y
      simp [rewired, exchange, Ne.symm hab, ba, aa]
    have no : ¬ S a y := fun h => yb (outA y h)
    simp [rewired, exchange, Ne.symm hab, ya, yb, no]
  by_cases ya : y = a
  · subst y
    have no : ¬ S x b := fun h => xa (intoB x h)
    simp [rewired, exchange, xa, xb, hab, no]
  by_cases yb : y = b
  · subst y
    simp [rewired, exchange, xa, xb, Ne.symm hab]
  simp [rewired, exchange, xa, xb, ya, yb]

#print axioms substitution
end Adjacent
