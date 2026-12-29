import Std

/- A two-input-per-coordinate family. The first tag is the colour.
   I indexes the data coordinates and J the independent selector slots. -/
namespace EndpointWiring

structure Vertex (I J : Type) where
  c : Bool
  t : Bool
  data : I → Bool
  flag : J → Bool

variable {I J : Type}
def src : Vertex I J := ⟨false, false, fun _ => false, fun _ => false⟩
def mid (d : I → Bool) : Vertex I J := ⟨false, true, d, fun _ => false⟩
def red (d : I → Bool) (σ : J → I) : Vertex I J := ⟨true, false, d, fun j => d (σ j)⟩

variable (d : I → Bool) (σ τ : J → I)

def S (x : Vertex I J) : Vertex I J :=
  ⟨x.t, !x.t, d, fun j => x.data (σ j) && !x.flag j⟩

def P (x : Vertex I J) : Vertex I J :=
  ⟨false, x.c, if x.c then d else fun _ => false,
    fun j => x.data (τ j) && x.flag j⟩

def Good := ∀ j, (d (τ j) && d (σ j)) = false

def endpoint (x : Vertex I J) :=
  (P d τ (S d σ x) = x) ≠ (S d σ (P d τ x) = x)

theorem source :
    P d τ (src : Vertex I J) = src ∧ S d σ src = mid d ∧
    (mid d : Vertex I J) ≠ src ∧ P d τ (S d σ src) = src := by
  refine ⟨rfl, rfl, ?_, ?_⟩
  · intro h
    cases h
  · simp [P, S, src]

theorem step : S d σ (mid d) = red d σ := by
  simp [S, mid, red]

theorem flags (z : I → Bool) (w : J → Bool)
    (hw : (fun j => d (τ j) && (z (σ j) && !w j)) = w) :
    w = (fun _ => false) ∧ ∀ j, (d (τ j) && z (σ j)) = false := by
  have fix (j : J) : ((d (τ j) && z (σ j)) && !w j) = w j := by
    rw [Bool.and_assoc]
    exact congrFun hw j
  have zf : w = fun _ => false := by
    funext j
    have hj := fix j
    cases hb : w j
    · rfl
    · simp [hb] at hj
  refine ⟨zf, fun j => ?_⟩
  simpa [zf] using fix j

theorem tails (x : Vertex I J) :
    P d τ (S d σ x) = x ↔ x = src ∨ (Good d σ τ ∧ x = mid d) := by
  constructor
  · intro hx
    cases x with
    | mk c t z w =>
      change Vertex.mk false t (if t then d else fun _ => false)
        (fun j => d (τ j) && (z (σ j) && !w j)) = Vertex.mk c t z w at hx
      obtain ⟨hc, _, hz, hw⟩ := Vertex.mk.inj hx
      obtain ⟨hzero, hgood⟩ := flags d σ τ z w hw
      subst c
      subst w
      subst z
      cases t
      · exact Or.inl rfl
      · exact Or.inr ⟨hgood, rfl⟩
  · rintro (rfl | ⟨h, rfl⟩)
    · exact (source d σ τ).2.2.2
    · rw [step d σ]
      simp [P, mid, red]
      exact funext h

theorem back (h : Good d σ τ) : P d τ (red d σ) = mid d := by
  simp [P, mid, red]
  exact funext h

theorem heads (x : Vertex I J) :
    S d σ (P d τ x) = x ↔ x = mid d ∨ (Good d σ τ ∧ x = red d σ) := by
  constructor
  · intro hx
    have hp : P d τ (S d σ (P d τ x)) = P d τ x := congrArg (P d τ) hx
    rcases (tails d σ τ _).mp hp with h | ⟨hg, h⟩
    · exact Or.inl (hx.symm.trans (congrArg (S d σ) h))
    · rw [h, step d σ] at hx
      exact Or.inr ⟨hg, hx.symm⟩
  · rintro (rfl | ⟨h, rfl⟩)
    · rfl
    · rw [back d σ τ h, step d σ]

theorem other (x : Vertex I J) (hx : x ≠ src) :
    endpoint d σ τ x ↔
    (Good d σ τ ∧ x = red d σ) ∨ (¬Good d σ τ ∧ x = mid d) := by
  have distinct : (red d σ : Vertex I J) ≠ mid d := by intro h; cases h
  unfold endpoint
  rw [propext (tails d σ τ x), propext (heads d σ τ x)]
  by_cases hm : x = mid d
  · subst x
    simp [hx, Ne.symm distinct]
  · simp [hx, hm]

theorem forced :
    ∃ v : Vertex I J, v ≠ src ∧ endpoint d σ τ v ∧ (v.c = true ↔ Good d σ τ) ∧
      ∀ x, x ≠ src → endpoint d σ τ x → x = v := by
  by_cases hg : Good d σ τ
  · have hr : (red d σ : Vertex I J) ≠ src := by intro h; cases h
    refine ⟨red d σ, hr, (other d σ τ _ hr).mpr (.inl ⟨hg, rfl⟩), by simp [red, hg], ?_⟩
    intro x hx he
    simpa [hg] using (other d σ τ x hx).mp he
  · have hm : (mid d : Vertex I J) ≠ src := by intro h; cases h
    refine ⟨mid d, hm, (other d σ τ _ hm).mpr (.inr ⟨hg, rfl⟩), by simp [mid, hg], ?_⟩
    intro x hx he
    simpa [hg] using (other d σ τ x hx).mp he

#print axioms source
#print axioms tails
#print axioms heads
#print axioms forced
end EndpointWiring
