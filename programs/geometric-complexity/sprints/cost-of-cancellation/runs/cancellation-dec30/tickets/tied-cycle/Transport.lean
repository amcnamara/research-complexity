import Std

/-!
The incidence argument after geometric exposure. D indexes simultaneous choices.
E is the observed graph, G its unsubdivided subgraph (both directions).
No finiteness or invertibility is needed for propagation along a G path.
-/
namespace TiedCycle

variable {V L D : Type}

inductive Path (G : V → V → Prop) (u : V) : V → Prop where
  | start : Path G u u
  | step {v w} : Path G u v → G v w → Path G u w

variable (G E : V → V → Prop) (f : V → V → L → L) (c : D → V → L)

theorem propagate (good : ∀ i j, G i j → ∀ d, f i j (c d i) = c d j)
    {i j : V} (p : Path G i j) {d e : D} (h : c d i = c e i) :
    c d j = c e j := by
  induction p with
  | start => exact h
  | @step v w _ vw ih =>
    rw [← good v w vw d, ← good v w vw e, ih]

/-- An observed chord inside a component must respect every simultaneous choice.
The chord itself can have hidden vertices. -/
theorem chord (good : ∀ i j, G i j → ∀ d, f i j (c d i) = c d j)
    (expose : ∀ i j, E i j → ∀ a, ∃ d, c d i = a ∧ c d j = f i j a)
    {i j : V} (p : Path G i j) (ij : E i j) (d : D) :
    f i j (c d i) = c d j := by
  obtain ⟨e, h, k⟩ := expose i j ij (c d i)
  exact k.symm.trans (propagate G f c good p h)

/-- A nonidentity closing edge after two identity edges forces a subdivision
on at least one of those two edges, regardless of the closing edge. -/
theorem triangle (good : ∀ i j, G i j → ∀ d, f i j (c d i) = c d j)
    (expose : ∀ i j, E i j → ∀ a, ∃ d, c d i = a ∧ c d j = f i j a)
    {u v w : V} (uw : E u w) (a : L)
    (twist : f u w a ≠ f v w (f u v a)) : ¬ (G u v ∧ G v w) := by
  rintro ⟨uv, vw⟩
  obtain ⟨d, h, k⟩ := expose u w uw a
  apply twist
  rw [← k, ← h, good u v uv d, good v w vw d]

#print axioms propagate
#print axioms chord
#print axioms triangle
end TiedCycle
