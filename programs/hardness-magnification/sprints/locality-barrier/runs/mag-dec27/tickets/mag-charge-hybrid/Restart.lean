import Mathlib.Logic.Relation
import Mathlib.Data.Nat.Basic

/-! A topological circuit with detached query answers. Several source units
may vary simultaneously. The paths built here need not consist of changing
vertices after a restart. -/
namespace HybridRestart

variable {I : Type} (wire : ℕ → ℕ → Prop) (matched : ℕ → Option ℕ)
  (src : I → ℕ → Prop) (cut : I → ℕ → Prop)

/-- One matched gate retains just the input pin of its controller. -/
def retained (u v : ℕ) : Prop :=
  wire u v ∧ (matched v = none ∨ matched v = some u)

/-- Start anywhere in the unit, follow retained edges, avoid its own cut. -/
def route (i : I) (v : ℕ) : Prop :=
  ∃ r, src i r ∧ ¬cut i r ∧ Relation.ReflTransGen
    (fun x y => retained wire matched x y ∧ ¬cut i y) r v

variable {wire matched src cut}
variable {different : ℕ → Prop}

/-- Only escape wires with a controller outside the originating unit must
be blocked. A new route may start at an unchanged raw source. -/
theorem restart
    (topo : ∀ {u v}, wire u v → u < v)
    (pin : ∀ {v r}, matched v = some r → wire r v)
    (raw : ∀ {i r}, src i r → ¬cut i r)
    (agree : ∀ {i v}, cut i v → ¬different v)
    (traceback : ∀ v, different v → (∃ i, src i v) ∨ ∃ u, wire u v ∧ different u)
    (sealed : ∀ {i u v r}, route wire matched src cut i u → wire u v →
      matched v = some r → u ≠ r → ¬src i r → ¬different v) :
    ∀ v, different v → ∃ i, route wire matched src cut i v := by
  intro v
  induction v using Nat.strong_induction_on with
  | h v ih =>
    intro hd
    rcases traceback v hd with ⟨i, hs⟩ | ⟨u, edge, hu⟩
    · exact ⟨i, v, hs, raw hs, Relation.ReflTransGen.refl⟩
    obtain ⟨i, reachable⟩ := ih u (topo edge) hu
    have away : ¬cut i v := fun cv => agree cv hd
    refine ⟨i, ?_⟩
    by_cases kept : retained wire matched u v
    · obtain ⟨s, hs, ok, path⟩ := reachable
      exact ⟨s, hs, ok, path.tail ⟨kept, away⟩⟩
    cases e : matched v with
    | none => exact (kept ⟨edge, Or.inl e⟩).elim
    | some r =>
      have other : u ≠ r := by
        intro he
        subst r
        exact kept ⟨edge, Or.inr e⟩
      by_cases inside : src i r
      · exact ⟨r, inside, raw inside, Relation.ReflTransGen.single
          ⟨⟨pin e, Or.inr e⟩, away⟩⟩
      exact (sealed reachable edge e other inside hd).elim

/-- Observations cannot differ after the same answer and cut values. -/
theorem intercepted
    (topo : ∀ {u v}, wire u v → u < v)
    (pin : ∀ {v r}, matched v = some r → wire r v)
    (raw : ∀ {i r}, src i r → ¬cut i r)
    (agree : ∀ {i v}, cut i v → ¬different v)
    (traceback : ∀ v, different v → (∃ i, src i v) ∨ ∃ u, wire u v ∧ different u)
    (sealed : ∀ {i u v r}, route wire matched src cut i u → wire u v →
      matched v = some r → u ≠ r → ¬src i r → ¬different v)
    {out : ℕ} (barrier : ∀ i, ¬route wire matched src cut i out) :
    ¬different out := by
  intro hd
  obtain ⟨i, path⟩ := restart (src := src) (cut := cut)
    (different := different) (wire := wire) (matched := matched) topo pin raw agree
    traceback sealed out hd
  exact barrier i path

#print axioms restart
#print axioms intercepted
end HybridRestart
