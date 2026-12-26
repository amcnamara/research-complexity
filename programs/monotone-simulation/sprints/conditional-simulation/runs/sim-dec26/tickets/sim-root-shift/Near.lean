import Std
namespace Near

/- Inside a ball of a positive centre the guard passes. Every guarded
   negative lies in the same two-sided comparison rectangle. -/
theorem posGuard (a b c t e g r : Nat)
    (inA : a ≤ c) (center : c = t)
    (gap : g ≤ r) (upper : a + b ≤ t + g)
    (guard : c ≤ a + e) :
    c - a ≤ e + r ∧ b ≤ e + r := by omega

/- Dually a positive must be in the rectangle whenever the upper clip
   at a negative centre is off. -/
theorem negGuard (a b c t e g r : Nat)
    (inA : a ≤ c) (center : c = t + g)
    (gap : g ≤ r) (lower : t ≤ a + b)
    (noClip : b ≤ e) :
    c - a ≤ e + r ∧ b ≤ e + r := by omega

theorem ball (a b c e g : Nat)
    (inA : a ≤ c) (near : c - a + b ≤ e) :
    c ≤ a + e ∧ b ≤ e ∧ c - a ≤ e + g ∧ b ≤ e + g := by omega

/- Recursion for clearing a colour. A present coordinate of a false
   injective row has no alternate. An absent coordinate of a true
   row with no alternate leaves its input unchanged. -/
theorem absent (alt child : Prop) (noAlt : ¬alt → child) : alt ∨ child := by
  exact Classical.or_iff_not_imp_left.mpr noAlt

theorem present (alt child : Prop)
    (injective : ¬alt) (reject : ¬child) : ¬(alt ∨ child) := by
  exact fun h => h.elim injective reject

/- Taking the dual of the sparse comparison reverses the constant
   exterior, without affecting the truth within the band. -/
theorem dual (inside truth : Prop) :
    (¬(¬inside ∨ ¬truth)) ↔ (inside ∧ truth) := by
  classical
  simp only [not_or, Classical.not_not]

#print axioms posGuard
#print axioms negGuard
#print axioms ball
#print axioms absent
#print axioms present
#print axioms dual
end Near
