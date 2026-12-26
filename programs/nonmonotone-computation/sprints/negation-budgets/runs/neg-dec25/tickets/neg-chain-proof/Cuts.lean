import Std

/-! Proof incidences in a single all-one rectangle. No DAG variable order
    or decomposability assumption is used. -/

namespace ProofCuts

variable {V I : Type}

/-- A row and the outside of the corresponding occurrence both draw ports
    from the same orientation. Positions in both parts are repeated. -/
structure Trace (V : Type) where
  bit : V → Bool
  row : V → Prop
  ctx : V → Prop

def repeatAt (x : Trace V) (v : V) := x.row v ∧ x.ctx v

def covers (x y : Trace V) := ∀ v, x.row v ∨ y.ctx v

def clean (x y : Trace V) := ∀ v, x.row v → y.ctx v → x.bit v = y.bit v

def sameMark (x y : Trace V) :=
  ∀ v, (repeatAt x v ↔ repeatAt y v) ∧ (repeatAt x v → x.bit v = y.bit v)

theorem cleanSplice (x y : Trace V) (back : covers y x)
    (eq : sameMark x y) : clean x y := by
  intro v xv yv
  apply (eq v).2
  rcases back v with yr | xc
  · exact (eq v).1.mpr ⟨yr, yv⟩
  · exact ⟨xv, xc⟩

theorem owner (a : I → Trace V) (cov : ∀ i j, covers (a i) (a j)) (v : V) :
    (∀ i, (a i).row v) ∨ (∀ i, (a i).ctx v) := by
  classical
  by_cases h : ∀ i, (a i).row v
  · exact Or.inl h
  · obtain ⟨i, bad⟩ := Classical.not_forall.mp h
    exact Or.inr (fun j => (cov i j v).resolve_left bad)

def oneL (x : Trace V) (v : V) := x.row v ∧ x.bit v = true
def oneR (x : Trace V) (v : V) := x.ctx v ∧ x.bit v = true
def hasOne (x y : Trace V) (v : V) := oneL x v ∨ oneR y v
def dom (E : V → V → Prop) (S : V → Prop) (v : V) := S v ∨ ∃ z, S z ∧ E v z
def indep (E : V → V → Prop) (S : V → Prop) :=
  ∀ u v, S u → S v → ¬E u v

/-- Soundness only needs to force independence on collision-free splices. -/
theorem noEdge (E : V → V → Prop) (a : I → Trace V)
    (cov : ∀ i j, covers (a i) (a j))
    (marks : ∀ i j, sameMark (a i) (a j))
    (ok : ∀ i j, clean (a i) (a j) → indep E (hasOne (a i) (a j)))
    (u v : V) (l : ∃ i, oneL (a i) u) (r : ∃ j, oneR (a j) v) :
    ¬ E u v := by
  obtain ⟨i, hi⟩ := l
  obtain ⟨j, hj⟩ := r
  exact ok i j (cleanSplice _ _ (cov j i) (marks i j))
    u v (Or.inl hi) (Or.inr hj)

/-- Domination by a single anchor in the rectangle chooses the cut.
    Every crossing edge loses an endpoint from the entire rectangle. -/
theorem cut (E : V → V → Prop) (sym : ∀ i j, E i j → E j i)
    (U W L M : V → Prop)
    (sep : ∀ i j, U i → W j → ¬E i j)
    (left : ∀ i, L i → U i) (right : ∀ i, M i → W i)
    (all : ∀ i, dom E L i ∨ dom E M i)
    (x y : V) (cross : E x y) (inL : dom E L x) (outL : ¬dom E L y) :
    ¬(U x ∨ W x) ∨ ¬(U y ∨ W y) := by
  classical
  by_cases hx : U x ∨ W x
  · right
    intro hy
    rcases hx with ux | wx
    · rcases hy with uy | wy
      · rcases (all y).resolve_left outL with my | ⟨z, mz, yz⟩
        · exact sep x y ux (right y my) cross
        · exact sep y z uy (right z mz) yz
      · exact sep x y ux wy cross
    · rcases hy with uy | wy
      · exact sep y x uy wx (sym _ _ cross)
      · rcases inL with lx | ⟨z, lz, xz⟩
        · exact sep x y (left x lx) wy cross
        · exact sep z x (left z lz) wx (sym _ _ xz)
  · exact Or.inl hx

#print axioms cleanSplice
#print axioms owner
#print axioms noEdge
#print axioms cut
end ProofCuts
