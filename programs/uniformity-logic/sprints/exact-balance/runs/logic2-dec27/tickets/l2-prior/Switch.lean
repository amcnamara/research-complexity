import Std

/- Walk proof for the insertion step in realization.md. Edges outside H
   have no short detour, even if H itself has many short cycles. -/
namespace BallSwitch

variable {V : Type}
abbrev Graph (V : Type) := V → V → Prop

def Sym (G : Graph V) := ∀ {x y}, G x y → G y x
def Pair (a b : V) : Graph V :=
  fun x y => (x = a ∧ y = b) ∨ (x = b ∧ y = a)
def add (G : Graph V) (a b : V) : Graph V :=
  fun x y => G x y ∨ Pair a b x y
def dropEdge (G : Graph V) (a b : V) : Graph V :=
  fun x y => G x y ∧ ¬Pair a b x y

inductive Walk (G : Graph V) : V → V → Nat → Prop
  | nil (a) : Walk G a a 0
  | step {a b z n} : G a b → Walk G b z n → Walk G a z (n+1)

variable {G H : Graph V} {s t a b x y : V} {n m g : Nat}

theorem Walk.mono (p : Walk G s t n) (f : ∀ i j, G i j → H i j) :
    Walk H s t n := by
  induction p with
  | nil => exact .nil _
  | step e _ ih => exact .step (f _ _ e) ih

theorem Walk.join (p : Walk G s t n) (q : Walk G t y m) :
    Walk G s y (n+m) := by
  induction p with
  | nil => simpa using q
  | step e _ ih =>
    rw [Nat.succ_add]
    exact .step e (ih q)

theorem Walk.rev (p : Walk G s t n) (h : Sym G) : Walk G t s n := by
  induction p with
  | nil => exact .nil _
  | step e _ ih => exact ih.join (.step (h e) (.nil _))

def Far (g : Nat) (G : Graph V) (s t : V) :=
  ∀ ⦃n⦄, Walk G s t n → g ≤ n

def Clean (g : Nat) (H G : Graph V) :=
  ∀ s t, G s t → ¬ H s t → Far g (dropEdge G s t) s t

def Via (G : Graph V) (s t a b : V) (n : Nat) :=
  ∃ i j, Walk G s a i ∧ Walk G b t j ∧ i+j+1 ≤ n

/-- A walk in the enlarged graph can be shortened to one using
    the fresh edge at most once, in either orientation. -/
theorem splitWalk (p : Walk (add G a b) s t n) :
    (∃ i, Walk G s t i ∧ i ≤ n) ∨ Via G s t a b n ∨ Via G s t b a n := by
  induction p with
  | nil => exact .inl ⟨0, .nil _, Nat.le_refl _⟩
  | @step u v w k e _ ih =>
    rcases e with old|⟨rfl, rfl⟩|⟨rfl, rfl⟩
    · rcases ih with ⟨i,p,hi⟩|⟨i,j,p,q,h⟩|⟨i,j,p,q,h⟩
      · exact .inl ⟨i+1, .step old p, by omega⟩
      · exact .inr (.inl ⟨i+1,j,.step old p,q,by omega⟩)
      · exact .inr (.inr ⟨i+1,j,.step old p,q,by omega⟩)
    · rcases ih with ⟨i,p,hi⟩|⟨i,j,_,q,h⟩|⟨i,j,_,q,h⟩
      · exact .inr (.inl ⟨0,i,.nil _,p,by omega⟩)
      · exact .inr (.inl ⟨0,j,.nil _,q,by omega⟩)
      · exact .inl ⟨j,q,by omega⟩
    · rcases ih with ⟨i,p,hi⟩|⟨i,j,_,q,h⟩|⟨i,j,_,q,h⟩
      · exact .inr (.inr ⟨0,i,.nil _,p,by omega⟩)
      · exact .inl ⟨j,q,by omega⟩
      · exact .inr (.inr ⟨0,j,.nil _,q,by omega⟩)

theorem farAfter (st : Far g G s t) (sa : Far g G s a) (sb : Far g G s b) :
    Far g (add G a b) s t := by
  intro n p
  rcases splitWalk p with ⟨i,q,h⟩|⟨i,j,q,_,h⟩|⟨i,j,q,_,h⟩
  · exact Nat.le_trans (st q) h
  · have := sa q
    omega
  · have := sb q
    omega

theorem Via.detour (sy : Sym G) (e : G s t)
    (p : Via (dropEdge G s t) s t a b n) (f : Far g G a b) : g ≤ n := by
  obtain ⟨i,j,l,r,h⟩ := p
  have l' : Walk G s a i := l.mono (fun _ _ z => z.1)
  have r' : Walk G b t j := r.mono (fun _ _ z => z.1)
  have := f ((l'.rev sy).join (.step e (r'.rev sy)))
  omega

theorem addClean (sy : Sym G) (h : Clean g H G) (f : Far g G a b) :
    Clean g H (add G a b) := by
  intro u v e outside n p
  rcases e with old|⟨rfl,rfl⟩|⟨rfl,rfl⟩
  · have lifted : Walk (add (dropEdge G u v) a b) u v n := by
      apply p.mono
      rintro i j ⟨ij,ne⟩
      exact ij.elim (fun q => .inl ⟨q,ne⟩) Or.inr
    rcases splitWalk lifted with ⟨i,q,hi⟩|via|via
    · exact Nat.le_trans (h _ _ old outside q) hi
    · exact via.detour sy old f
    · exact via.detour sy old (fun _ q => f (q.rev sy))
  · exact f (p.mono (fun _ _ z => z.1.resolve_right z.2))
  · apply f
    apply Walk.rev _ sy
    apply p.mono
    rintro i j ⟨edge,ne⟩
    exact edge.resolve_right (fun e => ne e.symm)

/-- Remove the edge xy outside H. Insert a-y and x-b. The two
    free endpoints a,b are allowed to coincide. -/
theorem switch (sy : Sym G) (h : Clean g H G) (edge : G x y) (out : ¬H x y)
    (ay : Far g G a y) (xa : Far g G x a) (xb : Far g G x b) :
    let K := dropEdge G x y
    Far g K a y ∧ Far g (add K a y) x b ∧ Clean g H (add (add K a y) x b) := by
  let K := dropEdge G x y
  have sk : Sym K := by
    rintro u v ⟨uv,ne⟩
    exact ⟨sy uv, fun e => ne (e.elim (fun a => .inr a.symm) (fun b => .inl b.symm))⟩
  have hk : Clean g H K := by
    intro u v e outside n p
    exact h _ _ e.1 outside (p.mono (fun _ _ z => ⟨z.1.1,z.2⟩))
  have restrict : ∀ {i j}, Far g G i j → Far g K i j :=
    fun {_ _} f _ p => f (p.mono (fun _ _ z => z.1))
  have f₁ := restrict ay
  have f₂ := farAfter (restrict xb) (restrict xa) (h _ _ edge out)
  have sk' : Sym (add K a y) := by
    rintro u v (uv | ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩)
    · exact .inl (sk uv)
    · exact .inr (.inr ⟨rfl,rfl⟩)
    · exact .inr (.inl ⟨rfl,rfl⟩)
  exact ⟨f₁,f₂,addClean sk' (addClean sk hk f₁) f₂⟩

#print axioms addClean
#print axioms switch
end BallSwitch
