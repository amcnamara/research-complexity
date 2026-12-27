import Lean

/- The implication in Section 1, with indices shifted by one.
   y i here is the off-path neighbour at x_(i+1), 0 ≤ i ≤ 9.
   A i spans x_(i+1) to x_(i+3).  E is adjacency off the path. -/

namespace DoublePath

variable {V : Type} {y : Nat → V} {E : V → V → Prop} {A : Nat → Prop}

def Near (E : V → V → Prop) (a b : V) : Prop := a = b ∨ E a b

-- A cycle using only one path edge at the centre.
-- Its return path either ends at the same side vertex, or leaves it by a
-- side edge which cannot be the third common edge with the spanning cycle.
def Return (E : V → V → Prop) (a b excluded : V) : Prop :=
  a = b ∨ ∃ u, E a u ∧ u ≠ excluded ∧ Near E u b

structure Data (y : Nat → V) (E : V → V → Prop) (A : Nat → Prop) : Prop where
  sym : ∀ {a b}, E a b → E b a
  far : ∀ {i j}, i + 2 < j → j ≤ 9 → y i ≠ y j
  gap : ∀ {i j}, i + 3 < j → j ≤ 9 → ¬ E (y i) (y j)
  cap : ∀ {i u v w}, i ≤ 9 → E (y i) u → E (y i) v → u ≠ v →
    E (y i) w → w = u ∨ w = v
  unique : ∀ {i j u v}, i ≤ 9 → j ≤ 9 → i ≠ j →
    E (y i) u → E (y i) v → u ≠ v → y i ≠ y j
  span : ∀ {i}, i ≤ 7 → A i → Near E (y i) (y (i+2))
  double : ∀ {i}, i ≤ 5 → ¬ A (i+1) →
    A i ∧ A (i+2) ∧
    Return E (y (i+2)) (y (i+1)) (y i) ∧
    Return E (y (i+2)) (y (i+3)) (y (i+4))

-- The four forced edges at a missing spanning cycle.
structure Cross (y : Nat → V) (E : V → V → Prop) (i : Nat) : Prop where
  left : E (y (i+2)) (y i)
  right : E (y (i+2)) (y (i+4))
  back : E (y (i+4)) (y (i+1))
  forward : E (y i) (y (i+3))

theorem forced (d : Data y E A) {i : Nat} (h : i ≤ 5) (m : ¬ A (i+1)) :
    Cross y E i := by
  obtain ⟨l,r,b,f⟩ := d.double h m
  have sep : y i ≠ y (i+4) := d.far (by omega) (by omega)
  have steps : E (y (i+2)) (y i) ∧ E (y (i+2)) (y (i+4)) := by
    rcases d.span (by omega) l with e|e <;> rcases d.span (by omega) r with w|w
    · exact False.elim (sep (e.trans w))
    · rw [← e] at w
      exact False.elim (d.gap (by omega) (by omega) w)
    · rw [w] at e
      exact False.elim (d.gap (by omega) (by omega) e)
    · exact ⟨d.sym e,w⟩
  obtain ⟨a,c⟩ := steps
  refine ⟨a,c,?_,?_⟩
  · rcases b with same|⟨u,eu,ne,nu⟩
    · exact False.elim (d.unique (by omega) (by omega) (by omega) a c sep same)
    · have eq := (d.cap (by omega) a c sep eu).resolve_left ne
      rw [eq] at nu
      exact nu.resolve_left (Ne.symm (d.far (by omega) (by omega)))
  · rcases f with same|⟨u,eu,ne,nu⟩
    · exact False.elim (d.unique (by omega) (by omega) (by omega) a c sep same)
    · have eq := (d.cap (by omega) a c sep eu).resolve_right ne
      rw [eq] at nu
      exact nu.resolve_left (d.far (by omega) (by omega))


-- A missing span forces the span three places to its right to be missing.
theorem propagate (d : Data y E A) {i : Nat} (h : i ≤ 2) (m : ¬ A (i+1)) :
    ¬ A (i+4) := by
  intro ha
  have c := forced d (by omega) m
  have n : y (i+2) ≠ y (i+1) :=
    d.unique (by omega) (by omega) (by omega) c.left c.right
      (d.far (by omega) (by omega))
  rcases d.span (by omega) ha with eq|e
  · exact d.unique (by omega) (by omega) (by omega) (d.sym c.right) c.back n eq
  · rcases d.cap (by omega) (d.sym c.right) c.back n e with a|a
    · exact d.far (by omega) (by omega) a.symm
    · exact d.far (by omega) (by omega) a.symm

-- Two such crosses force three distinct off-path neighbours at y (i+3).
theorem present (d : Data y E A) {i : Nat} (h : i ≤ 2) : A (i+1) := by
  apply Classical.byContradiction
  intro m
  have c := forced d (by omega) m
  have c' := forced d (i := i+3) (by omega) (propagate d h m)
  have n : y (i+5) ≠ y (i+6) :=
    d.unique (by omega) (by omega) (by omega) c'.left c'.right
      (d.far (by omega) (by omega))
  rcases d.cap (by omega) (d.sym c'.left) c'.forward n (d.sym c.forward) with a|a
  · exact d.far (by omega) (by omega) a
  · exact d.far (by omega) (by omega) a

theorem spans (d : Data y E A) : A 1 ∧ A 3 ∧ A 5 := by
  refine ⟨present d (i := 0) (by decide), present d (i := 2) (by decide), ?_⟩
  have h2 := present d (i := 1) (by decide)
  apply Classical.byContradiction
  intro m
  have c := forced d (i := 4) (by decide) m
  have n : y 6 ≠ y 7 := d.unique (by decide) (by decide) (by decide)
    c.left c.right (d.far (by decide) (by decide))
  rcases d.span (by decide) h2 with eq|e
  · exact d.unique (by decide) (by decide) (by decide) (d.sym c.left) c.forward n eq.symm
  · rcases d.cap (by decide) (d.sym c.left) c.forward n (d.sym e) with a|a
    · exact d.far (by decide) (by decide) a
    · exact d.far (by decide) (by decide) a

theorem contradiction (d : Data y E A)
    (geodesic : Near E (y 1) (y 3) → Near E (y 3) (y 5) → Near E (y 5) (y 7) → False) :
    False := by
  obtain ⟨a,b,c⟩ := spans d
  exact geodesic (d.span (by decide) a) (d.span (by decide) b) (d.span (by decide) c)

#print axioms DoublePath.contradiction

end DoublePath
