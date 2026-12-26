import Std

/-! Structural implications for the directed grid in exceptions.md.
    Arguments about the distribution on orientations are separate. -/

namespace ProofGrid

variable {V I J : Type}

/-- The designated owner supplies a port in every incidence of its class. -/
theorem sampled (left right : V → Prop)
    (U W : V → Prop) (owner : V → Bool)
    (lo : ∀ v, owner v = true → left v → U v)
    (ro : ∀ v, owner v = false → right v → W v)
    (v : V) (l : left v) (r : right v) : U v ∨ W v := by
  cases hv : owner v
  · exact Or.inr (ro v hv r)
  · exact Or.inl (lo v hv l)

/-- An edge witnessed by opposite sides appears in one splice of the grid. -/
theorem witnessed (E : V → V → Prop) (L : I → V → Prop) (M : J → V → Prop)
    (u v : V) (uv : E u v) (hu : ∃ i, L i u) (hv : ∃ j, M j v) :
    ∃ i j, E u v ∧ L i u ∧ M j v := by
  obtain ⟨i, l⟩ := hu
  obtain ⟨j, r⟩ := hv
  exact ⟨i, j, uv, l, r⟩

def rem (U D : V → Prop) (v : V) := U v ∧ ¬D v
def dom (E : V → V → Prop) (W : V → Prop) (v : V) :=
  W v ∨ ∃ u, W u ∧ E v u

/-- The surviving difference misses the closed neighborhood before deletion. -/
theorem avoid (E : V → V → Prop) (U W D : V → Prop)
    (hit : ∀ u v, U u → W v → E u v → D u)
    (x : V) (hu : rem U D x) (hw : ¬rem W D x) :
    ¬dom E W x := by
  rintro (wx | ⟨y, wy, xy⟩)
  · exact hw ⟨wx, hu.2⟩
  · exact hu.2 (hit x y hu.1 wy xy)

/-- Choose a balanced integer size including the left difference, avoiding
    the right difference. The leftover vertices are flexible. -/
theorem capacity (n l r : Nat) (hn : 2 ≤ n) (fit : l + r ≤ n)
    (lc : 3*l ≤ 2*n) (rc : 3*r ≤ 2*n) :
    ∃ a, 3*a ≥ n ∧ 3*a ≤ 2*n ∧ l ≤ a ∧ a+r ≤ n := by
  refine ⟨max l ((n+2)/3), ?_⟩
  omega

/-- Regardless of how the flexible positions are filled, the missing
    vertices cover the cut. -/
theorem cover (E : V → V → Prop) (U W D A : V → Prop)
    (hit : ∀ u v, U u → W v → E u v → D u)
    (placeL : ∀ x, rem U D x → ¬rem W D x → A x)
    (placeR : ∀ x, rem W D x → ¬rem U D x → ¬A x)
    (x y : V) (cx : A x) (cy : ¬A y) (xy : E x y)
    (hx : U x ∨ W x) (hy : U y ∨ W y) :
    D x ∨ D y := by
  classical
  by_cases dx : D x
  · exact Or.inl dx
  by_cases dy : D y
  · exact Or.inr dy
  have ux : U x := by
    rcases hx with yes | wx
    · exact yes
    · exact Classical.byContradiction fun nx =>
        placeR x ⟨wx, dx⟩ (fun h => nx h.1) cx
  have wy : W y := by
    rcases hy with uy | yes
    · exact Classical.byContradiction fun ny =>
        cy (placeL y ⟨uy, dy⟩ (fun h => ny h.1))
    · exact yes
  exact Or.inl (hit x y ux wy xy)

/-- At a doubled position the incoming port is forced by the fixed context. -/
theorem forced (r c : Bool)
    (both : (r = false ∨ c = false) ∧ (r = true ∨ c = true)) :
    r = !c := by
  cases r <;> cases c <;> simp_all

#print axioms sampled
#print axioms witnessed
#print axioms avoid
#print axioms capacity
#print axioms cover
#print axioms forced
end ProofGrid
