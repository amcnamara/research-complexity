import Std

namespace CrossCounts

/- For a fixed cell take w to be its vertex indicator. An odd path from
   x to t starts and ends with an addition. p and q are the cell
   incidences added and removed on the path, before deleting edge xt. -/
inductive Odd {V : Type} (w : V → Nat) : V → V → Nat → Nat → Prop where
  | single (x t : V) : Odd w x t (w x + w t) 0
  | prepend (x y z t : V) {p q : Nat} (tail : Odd w z t p q) :
      Odd w x t (w x + w y + p) (w y + w z + q)

theorem incidences {V : Type} {w : V → Nat} {x t : V} {p q : Nat}
    (h : Odd w x t p q) : p = q + w x + w t := by
  induction h with
  | single => omega
  | prepend _ _ _ _ _ ih => omega

/- A losing exchange can have removed several necessary positions.
   The end of the restoration chain need only be winning. -/
inductive Fill {W : Type} (add : W → W → Prop) : W → W → Prop where
  | stop (x : W) : Fill add x x
  | next {x y z : W} (h : add x y) (tail : Fill add y z) : Fill add x z

theorem restoration {W : Type} {add : W → W → Prop} (s : W → Nat)
    (win : W → Prop) [DecidablePred win]
    (mono : ∀ a b, add a b → s a ≤ s b)
    (boundary : ∀ a b, add a b → ¬win a → win b → s a < s b)
    {x z : W} (h : Fill add x z) :
    s x ≤ s z ∧ (¬win x → win z → s x < s z) := by
  induction h with
  | stop a =>
    exact ⟨Nat.le_refl _, fun hn hw => False.elim (hn hw)⟩
  | @next a b c hab _ ih =>
    have ab := mono a b hab
    refine ⟨Nat.le_trans ab ih.1, ?_⟩
    intro ha hc
    by_cases hb : win b
    · exact Nat.lt_of_lt_of_le (boundary a b hab ha hb) ih.1
    · exact Nat.lt_of_le_of_lt ab (ih.2 hb hc)

#print axioms incidences
#print axioms restoration
end CrossCounts
