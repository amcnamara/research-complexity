/- Entrywise comparisons on two actual inputs. No independence hypothesis. -/
import Mathlib.Data.Nat.Basic

namespace Entries

/-- A translation can depend on the projection under observation. -/
theorem move {W : Type} [Preorder W] (x y z : W) (rail : W → Prop)
    (mono : ∀ a b, a ≤ b → rail a → rail b)
    (symmetry : rail x ↔ rail z) (subword : z ≤ y) :
    rail x → rail y :=
  fun hit => mono _ _ subword (symmetry.mp hit)

/-- A false contradiction at one unit of loss needs no matched
    inconsistent witness, since a live lower producer is already exact. -/
theorem contradiction (h low high : Nat) (lift : low < high)
    (bottom : h ≤ low) (internal : Prop) (x y : Bool → Prop)
    (exactPos : h = low → ∀ b, x b → b = false)
    (noEdge : ¬ internal → ∀ b, x b → b = false)
    (consistent : y false)
    (inconsistent : internal → h + 2 ≤ high → y true) :
    ∀ b, x b → y b := by
  intro b hb
  by_cases hit : h = low
  · rw [exactPos hit _ hb]
    exact consistent
  by_cases edge : internal
  · cases b
    · exact consistent
    · exact inconsistent edge (by omega)
  rw [noEdge edge _ hb]
  exact consistent

/-- For a pinned-zero exterior incidence only the zero rail is needed.
    Otherwise a matched witness can supply either bit. -/
theorem rhs (pinned : Prop) (x y : Bool → Prop)
    (prune : pinned → ¬ x true) (zero : y false)
    (one : ¬ pinned → y true) : ∀ b, x b → y b := by
  intro b hb
  cases b
  · exact zero
  · exact one (fun h => prune h hb)

/-- The negative has a fixed parity value. If two endpoint choices
    respect an uncertain common edge, its two contributions cancel. -/
theorem pair (m e p q a b : Bool)
    (fa : (a ^^ (m && e)) = p) (fb : (b ^^ (m && e)) = q) :
    (a ^^ b) = (p ^^ q) := by
  subst p
  subst q
  cases m <;> cases e <;> cases a <;> cases b <;> decide

/-- An interval partition with short intersections with a band
    requires many different flags. -/
theorem flagPrice (band count width level : Nat)
    (covers : band ≤ count * width) (fits : count ≤ 2 ^ level) :
    band ≤ 2 ^ level * width :=
  Nat.le_trans covers (Nat.mul_le_mul_right width fits)

#print axioms move
#print axioms contradiction
#print axioms rhs
#print axioms pair
#print axioms flagPrice
end Entries
