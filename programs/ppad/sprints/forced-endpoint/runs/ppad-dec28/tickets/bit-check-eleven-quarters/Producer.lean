import Std

/- A cut circuit restricted to the ancestors of one operand H_j, including
   a fresh terminal for the wire delivering that operand. The terminal is
   outside F, even if its single producer lies in F. -/
namespace EntryFeed
variable {V : Type}

structure Cone (V : Type) where
  rank : V → Nat
  wire : V → V → Prop
  earlier : ∀ u v, wire u v → rank u < rank v
  kept : V → Prop
  terminal : V
  outside : ¬ kept terminal
  boundary : V → Prop
  exits : ∀ u v, wire u v → kept u → ¬ kept v → boundary u
  last : V
  stop : V → Prop
  marks : ∀ u, boundary u → u ≠ last → stop u

namespace Cone
variable (g : Cone V)

/-- Follow a changed input backward until it first crosses into A.
    D is the set of gates with distinct values in two evaluations. -/
theorem crossing (A D : V → Prop)
    (prev : ∀ v, D v → ¬ A v → ∃ u, g.wire u v ∧ D u)
    (out : ¬ A g.terminal) (diff : D g.terminal) :
    ∃ u v, A u ∧ ¬ A v ∧ g.wire u v ∧ D u := by
  suffices ∀ n v, g.rank v = n → ¬ A v → D v →
      ∃ u w, A u ∧ ¬ A w ∧ g.wire u w ∧ D u from
    this _ _ rfl out diff
  intro n
  induction n using Nat.strongRecOn with
  | ind n ih =>
    intro v hv off dv
    obtain ⟨u, e, du⟩ := prev v dv off
    by_cases hu : A u
    · exact ⟨u, v, hu, off, e, du⟩
    · exact ih _ (hv ▸ g.earlier u v e) u rfl hu du

/-- The tests can have unrelated control settings. Only their cone, marking
    and operand are common. In each test the changed data start on its arm.
    Within the ancestor cone, kept edges cannot leave that arm before the
    meeting, which is downstream of the operand and absent from the cone. -/
theorem common {I : Type} (arm D : I → V → Prop)
    (kept : ∀ i u, arm i u → g.kept u)
    (privateArm : ∀ i u, arm i u → ¬ g.stop u)
    (along : ∀ i u v, arm i u → g.wire u v → g.kept v → arm i v)
    (prev : ∀ i v, D i v → ¬ arm i v → ∃ u, g.wire u v ∧ D i u)
    (hit : ∀ i, D i g.terminal) :
    ∀ i, arm i g.last ∧ D i g.last := by
  intro i
  have off : ¬ arm i g.terminal := fun h => g.outside (kept i _ h)
  obtain ⟨u, v, hu, hv, e, du⟩ := g.crossing _ _ (prev i) off (hit i)
  have ext : ¬ g.kept v := fun h => hv (along i u v hu e h)
  have bound := g.exits u v e (kept i u hu) ext
  have eq : u = g.last := by
    apply Classical.byContradiction
    intro ne
    exact privateArm i u hu (g.marks u bound ne)
  rw [← eq]
  exact ⟨hu, du⟩

/-- At the two zero data values the last producer is unchanged in a dead
    subtree. A change at the terminal, with no change starting outside F,
    therefore consumes an earlier live mark. A direct feed cannot do this. -/
theorem reserve (D live : V → Prop)
    (prev : ∀ v, D v → ¬ g.kept v → ∃ u, g.wire u v ∧ D u)
    (reach : ∀ u, g.kept u → D u → live u)
    (stable : ¬ D g.last) (diff : D g.terminal) :
    ∃ u, g.boundary u ∧ u ≠ g.last ∧ g.stop u ∧ live u := by
  obtain ⟨u, v, hu, hv, e, du⟩ := g.crossing _ _ prev g.outside diff
  have bound := g.exits u v e hu hv
  have ne : u ≠ g.last := fun eq => stable (eq ▸ du)
  exact ⟨u, bound, ne, g.marks u bound ne, reach u hu du⟩

#print axioms crossing
#print axioms common
#print axioms reserve
end Cone
end EntryFeed
