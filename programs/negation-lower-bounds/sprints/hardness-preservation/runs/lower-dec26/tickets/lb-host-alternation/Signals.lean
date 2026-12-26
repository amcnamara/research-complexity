import Std

/-!
Checks for reconstructing safe signs from deletion counts and for
the list of positions lying in surplus buckets on every row.
The bucket design and circuit implementation are external.
-/
namespace Alternation.Signals

/-- r is the global surplus and e is the surplus on erased buckets.
bit is the possibly present position outside those buckets. -/
theorem label {p r y t e bit keep : Nat}
    (size : y = p + r) (withinRow : t ≤ p) (total : e ≤ r)
    (binary : bit ≤ 1) (erase : keep + t + e + bit = y) :
    (p-t ≤ keep ↔ bit = 0 ∨ e < r) := by
  omega

/-- A position flagged negative has a bucket isolating it from
other conflicts. forced counts all present, unflagged positions. -/
theorem exclusive {capacity quota actual forced conflict rest : Nat}
    (cap : quota ≤ actual) (binary : conflict ≤ 1)
    (sur : conflict = 1 → quota < actual)
    (isolate : forced + conflict = actual)
    (others : rest + 1 + forced = capacity) :
    ¬ capacity - quota ≤ rest := by
  omega

theorem exact {capacity quota rest neg : Nat}
    (binary : neg ≤ 1)
    (partition : rest + neg + quota = capacity) :
    capacity - quota ≤ rest ↔ neg = 0 := by
  omega

/-- If 2D columns collapse to D or fewer symbols in every row,
each row loses at least D from duplicates. Charge every duplicate
to a colliding pair. Use a strict upper bound on the pair count. -/
theorem listBound {D q pairs loss : Nat}
    (lower : q * D ≤ loss)
    (upper : loss ≤ 5 * pairs)
    (pairsBound : pairs < (2 * D) * D)
    (rows : 10 * D ≤ q) : False := by
  have a := Nat.mul_le_mul_right D rows
  have b : 5 * ((2 * D) * D) = 10 * D * D := by
    rw [← Nat.mul_assoc, ← Nat.mul_assoc]
  omega

/-- Use the signed source at the coherent word forced by the
negative signals. The structurally supplied positive list can omit
some of its ones. -/
theorem safe {α : Type} (F Y P N : α → Prop)
    (sub : ∀ v, F v → Y v) (complement : ∀ v, N v ↔ ¬F v)
    (exclude : ∀ v, N v → ¬P v)
    (h : (α → Prop) → Prop)
    (mono : ∀ X Z, (∀ v, X v → Z v) → h X → h Z)
    (c : (α → Prop) → (α → Prop) → Prop)
    (positive : ∀ A B A' B', (∀ v, A v → A' v) → (∀ v, B v → B' v) →
      c A B → c A' B')
    (agrees : ∀ X, c X (fun v => ¬X v) → h X)
    (enabled : c P N) : h Y := by
  apply mono F Y sub
  apply agrees
  apply positive P N _ _ _ _ enabled
  · intro v pv
    exact Classical.byContradiction (fun n => exclude v ((complement v).mpr n) pv)
  · exact fun v => (complement v).mp

#print axioms label
#print axioms exclusive
#print axioms exact
#print axioms listBound
#print axioms safe
end Alternation.Signals
