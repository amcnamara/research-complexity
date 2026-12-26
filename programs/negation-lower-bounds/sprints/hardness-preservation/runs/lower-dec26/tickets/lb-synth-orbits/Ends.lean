import Std

/- R is the symmetric missing-edge relation. Slots 0,1,2 go to
a,b,c, the vertices of an induced path in the complement. -/
namespace Extremes
variable {V : Type} (R : V → V → Prop) (t : V → Nat)

def chosen (x : V) : Prop :=
  ∀ y, y ≠ x → R x y → t x < t y

def apart (p : V → Prop) : Prop :=
  ∀ x y, p x → p y → x ≠ y → ¬ R x y

theorem independent (sym : ∀ x y, R x y → R y x) :
    apart R (chosen R t) := by
  intro x y hx hy ne h
  exact (Nat.lt_asymm (hx y ne.symm h) (hy x ne (sym x y h)))

/-- The path's last vertex can be added. This is the strictness part
of the reciprocal degree bound, given the stated order. -/
theorem enlarge (sym : ∀ x y, R x y → R y x) (a b c : V)
    (ab : R a b) (bc : R b c) (ac : ¬ R a c)
    (ta : t a = 0) (tb : t b = 1) (tc : t c = 2)
    (first : ∀ x, x ≠ a → x ≠ b → x ≠ c → 2 < t x) :
    ¬ chosen R t c ∧ apart R (fun x => chosen R t x ∨ x = c) := by
  have nb : a ≠ b := by intro h; rw [h] at ta; omega
  have nc : b ≠ c := by intro h; rw [h] at tb; omega
  have extra (x : V) (h : chosen R t x) (ne : x ≠ c) : ¬ R x c := by
    intro edge
    have ax : x ≠ a := fun e => ac (e ▸ edge)
    have bx : x ≠ b := by
      intro e
      subst x
      have impossible := h a nb (sym a b ab)
      omega
    have late := first x ax bx ne
    have early := h c ne.symm edge
    omega
  constructor
  · intro h
    have bad := h b nc (sym b c bc)
    omega
  · intro x y hx hy ne edge
    rcases hx with hx | rfl <;> rcases hy with hy | rfl
    · exact independent R t sym x y hx hy ne edge
    · exact extra x hx ne edge
    · exact extra y hy ne.symm (sym _ _ edge)
    · exact ne rfl

/-- At equality in the degree score the test for strict excess after
forcing an edge is its complement, even with a different scale. -/
theorem layer (w w' d : Nat) (e : Prop)
    (eq : w = d) (keep : e → w' = w) (rise : ¬e → w < w') :
    d < w' ↔ ¬e := by
  constructor
  · intro h bit
    have := keep bit
    omega
  · intro h
    have := rise h
    omega

/-- The same middle law must serve both links. Clear a common
denominator or read the inequalities in an ordered field. -/
theorem cap {mass loss mid : Nat}
    (left : mass ≤ mid + loss) (right : mid ≤ loss) :
    mass ≤ 2*loss := by omega

#print axioms independent
#print axioms enlarge
#print axioms layer
#print axioms cap
end Extremes
