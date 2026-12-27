import Mathlib.Logic.Relation
import Mathlib.Data.Nat.Basic

/-! The reachability argument for a matched circuit with one varying source.
The natural numbers index a topological order including inputs. -/
namespace GateBlocking

variable {wire : ℕ → ℕ → Prop} {owner : ℕ → Option ℕ} {i : ℕ}

/-- The incoming wire not belonging to a matched source is removed. -/
def keep (wire : ℕ → ℕ → Prop) (owner : ℕ → Option ℕ) (u v : ℕ) : Prop :=
  wire u v ∧ (owner v = none ∨ owner v = some u)

abbrev reaches (wire : ℕ → ℕ → Prop) (owner : ℕ → Option ℕ) :=
  Relation.ReflTransGen (keep wire owner)

/-- If gate g is matched to i, an earlier direct use of i was already
matched. Otherwise exchanging g for that use improves the index sum. -/
theorem no_return
    (topo : ∀ {u v}, wire u v → u < v)
    (unique : ∀ {g h}, owner g = some i → owner h = some i → g = h)
    (early : ∀ {g h}, owner g = some i → wire i h → h < g → owner h ≠ none)
    {g v : ℕ} (owns : owner g = some i)
    (path : reaches wire owner i v) (lt : v < g) :
    v = i := by
  induction path with
  | refl => rfl
  | @tail u v _ e ih =>
    obtain ⟨edge, alt⟩ := e
    have eq := ih (lt_trans (topo edge) lt)
    subst u
    rcases alt with free | matched
    · exact (early owns edge lt free).elim
    · exact ((ne_of_lt lt) (unique matched owns)).elim

/-- Difference propagation at a fixed setting of every detached answer.
The forcing hypothesis is needed only at reachable, removed incoming wires
whose matched source differs from the variable i. -/
theorem all_differences_reachable
    (topo : ∀ {u v}, wire u v → u < v)
    (unique : ∀ {g h}, owner g = some i → owner h = some i → g = h)
    (early : ∀ {g h}, owner g = some i → wire i h → h < g → owner h ≠ none)
    (different : ℕ → Prop)
    (back : ∀ v, different v → v = i ∨ ∃ u, wire u v ∧ different u)
    (force : ∀ {u v r}, reaches wire owner i u → wire u v →
      owner v = some r → u ≠ r → r ≠ i → ¬different v) :
    ∀ v, different v → reaches wire owner i v := by
  intro v
  induction v using Nat.strong_induction_on with
  | h v ih =>
    intro hd
    rcases back v hd with rfl | ⟨u, edge, hu⟩
    · exact Relation.ReflTransGen.refl
    have path := ih u (topo edge) hu
    cases h : owner v with
    | none => exact path.tail ⟨edge, Or.inl h⟩
    | some r =>
      by_cases hr : u = r
      · subst r
        exact path.tail ⟨edge, Or.inr h⟩
      have other : r ≠ i := by
        intro hi
        subst r
        exact hr (no_return topo unique early h path (topo edge))
      exact (force path edge h hr other hd).elim

#print axioms no_return
#print axioms all_differences_reachable
end GateBlocking
