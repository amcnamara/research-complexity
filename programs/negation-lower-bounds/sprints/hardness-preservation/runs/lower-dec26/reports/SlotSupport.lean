import Std

namespace SlotSupport

/-- In two minimal yes words touching the group, the same physical
    slot is forced high. Each exchanged word therefore passes. -/
theorem swap {Outside Inside : Type} (zero : Inside)
    (slot : Inside → Prop) (out : Outside → Prop → Prop)
    (mono : ∀ x a b, (a → b) → out x a → out x b)
    (x y : Outside) (a b : Inside)
    (hx : out x (slot a)) (hy : out y (slot b))
    (nx : ¬ out x (slot zero)) (ny : ¬ out y (slot zero)) :
    out x (slot b) ∧ out y (slot a) := by
  have ha : slot a := Classical.byContradiction fun h =>
    nx (mono x _ _ (fun p => False.elim (h p)) hx)
  have hb : slot b := Classical.byContradiction fun h =>
    ny (mono y _ _ (fun p => False.elim (h p)) hy)
  exact ⟨mono x _ _ (fun _ => hb) hx, mono y _ _ (fun _ => ha) hy⟩

/-- At a given vertex, each swapped word has degree at least one. -/
theorem sameEndpoints (a b x y : Nat) (hx : a + x = 1) (hy : b + y = 1)
    (xy : a + y ≥ 1) (yx : b + x ≥ 1) : a = b := by
  omega

/-- Normalize expansion by 96. A fragmented remainder without a strict
    majority component contradicts the total degree of the deleted points. -/
theorem largeComponent (m d : Nat) (positive : 0 < m)
    (small : 64 * 96 * 27 * (1 + 96 * 27) * d ≤ m)
    (fragments : m - d ≤ 96 * 27 * d) : False := by
  omega

/-- The retained component still permits the same initial discard bound
    as the undamaged expansion argument. -/
theorem discard (m d rest heavy : Nat)
    (small : 64 * 96 * 27 * (1 + 96 * 27) * d ≤ m)
    (outside : rest ≤ 96 * 27 * d)
    (large : 64 * 96 * 27 * (1 + heavy) ≤ m) :
    32 * 96 * 27 * (d + rest + 1 + heavy) ≤ m := by
  omega

end SlotSupport

#print axioms SlotSupport.swap
#print axioms SlotSupport.sameEndpoints
#print axioms SlotSupport.largeComponent
#print axioms SlotSupport.discard
