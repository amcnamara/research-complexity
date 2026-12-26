import Std

/-!
Endpoint criterion for a first monotone signal on a majority of two copies
and one independent test. Both masks are arbitrary predicates on coordinates.
There is no symmetry requirement on the signal or equality of masks.
-/

namespace Host

abbrev Cube (I : Type) := I → Bool
variable {I K : Type}

def edge (a : Bool) : Cube I := fun _ => a

def sub (x y : Cube I) : Prop := ∀ i, x i = true → y i = true
def same (A : I → Prop) (x y : Cube I) : Prop := ∀ i, A i → x i = y i

variable (T : Cube I → Bool) (R : Cube K → Bool)
abbrev Signal (I K : Type) := Cube I → Cube I → Cube K → Bool

def rising (g : Signal I K) : Prop :=
  ∀ x y z x' y' z', sub x x' → sub y y' → sub z z' → g x y z = true → g x' y' z' = true

def uses (A B : I → Prop) (g : Signal I K) : Prop :=
  ∀ x x' y y' z, same A x x' → same B y y' → g x y z = g x' y' z

/-- If the fixed child and the independent test disagree, the remaining
child survives. Its two extremes must give opposite answers on the signal. -/
def blocks (g : Signal I K) : Prop :=
  ∀ x z, T x ≠ R z → ∀ a, g (edge a) x z = a ∧ g x (edge a) z = a

def certifies (A : I → Prop) : Prop :=
  ∀ z x, same A x (edge (R z)) → T x = R z

variable {T R}

theorem corner (ends : ∀ a, T (edge a) = a)
    {g : Signal I K} (h : blocks T R g) (z : Cube K) :
    g (edge true) (edge false) z = R z ∧ g (edge false) (edge true) z = R z := by
  cases hz : R z with
  | false => exact (h (edge true) z (by simp [ends, hz]) false).symm
  | true => exact h (edge false) z (by simp [ends, hz]) true

theorem necessary (ends : ∀ a, T (edge a) = a)
    {A B : I → Prop} {g : Signal I K} (read : uses A B g) (h : blocks T R g) :
    certifies T R A ∧ certifies T R B := by
  have each (z : Cube K) (x : Cube I) (d : T x ≠ R z) :
      ¬ same A x (edge (R z)) ∧ ¬ same B x (edge (R z)) := by
    let a := !(R z)
    have off : T (edge a) ≠ R z := by rw [ends]; simp [a]
    have diff : a ≠ R z := by simp [a]
    have eq := h x z d a
    have out := h (edge a) z off (R z)
    constructor
    · intro hx
      exact diff (eq.2.symm.trans ((read _ _ _ _ z hx (fun _ _ => rfl)).trans out.1))
    · intro hx
      exact diff (eq.1.symm.trans ((read _ _ _ _ z (fun _ _ => rfl) hx).trans out.2))
  exact ⟨fun z x hx => Classical.byContradiction (fun d => (each z x d).1 hx),
    fun z x hx => Classical.byContradiction (fun d => (each z x d).2 hx)⟩

/-- The two monotone tests on a view are the conjunction and disjunction
of the visible bits. -/
def allOn (A : I → Prop) (x : Cube I) := ∀ i, A i → x i = true
def anyOn (A : I → Prop) (x : Cube I) := ∃ i, A i ∧ x i = true

noncomputable def probe (R : Cube K → Bool) (A B : I → Prop) : Signal I K :=
  fun x y z => by
    classical
    exact decide ((allOn A x ∨ allOn B y) ∧ (R z = true ∨ (anyOn A x ∧ anyOn B y)))

variable {A B : I → Prop}

theorem visible : uses A B (probe R A B) := by
  intro x x' y y' z hx hy
  have both {S : I → Prop} {w w' : Cube I} (hw : same S w w') :
      (allOn S w ↔ allOn S w') ∧ (anyOn S w ↔ anyOn S w') := by
    constructor
    · exact ⟨fun h i hi => (hw i hi).symm.trans (h i hi),
        fun h i hi => (hw i hi).trans (h i hi)⟩
    · constructor
      · rintro ⟨i, hi, e⟩
        exact ⟨i, hi, (hw i hi).symm.trans e⟩
      · rintro ⟨i, hi, e⟩
        exact ⟨i, hi, (hw i hi).trans e⟩
  apply Bool.eq_iff_iff.mpr
  simp only [probe, decide_eq_true_eq, (both hx).1, (both hx).2, (both hy).1, (both hy).2]

theorem positive (mono : ∀ z z', sub z z' → R z = true → R z' = true) :
    rising (probe R A B) := by
  intro x y z x' y' z' hx hy hz
  simp only [probe, decide_eq_true_eq]
  rintro ⟨h, k⟩
  constructor
  · exact h.imp (fun f i hi => hx i (f i hi)) (fun f i hi => hy i (f i hi))
  · rcases k with r | ⟨⟨i,hi,fi⟩, ⟨j,hj,fj⟩⟩
    · exact .inl (mono z z' hz r)
    · exact .inr ⟨⟨i, hi, hx i fi⟩, ⟨j, hj, hy j fj⟩⟩

theorem sufficient (ends : ∀ a, T (edge a) = a)
    (ha : certifies T R A) (hb : certifies T R B) :
    blocks T R (probe R A B) := by
  intro x z d a
  have off {S : I → Prop} (h : certifies T R S) (y : Cube I) (hy : T y ≠ R z) :
      (R z = true → ¬ allOn S y) ∧ (R z = false → anyOn S y) := by
    constructor
    · intro hz hon
      exact hy (h z y fun i hi => (hon i hi).trans hz.symm)
    · intro hz
      apply Classical.byContradiction
      intro n
      apply hy
      apply h z
      intro i hi
      rw [hz]
      exact Bool.eq_false_iff.mpr (fun e => n ⟨i,hi,e⟩)
  cases hz : R z with
  | false =>
    have ht : T (edge true) ≠ R z := by simp [ends,hz]
    have ax := (off ha x d).2 hz
    have bx := (off hb x d).2 hz
    have atp := (off ha _ ht).2 hz
    have btp := (off hb _ ht).2 hz
    have atop : allOn A (edge true) := fun _ _ => rfl
    have btop : allOn B (edge true) := fun _ _ => rfl
    have abot : ¬ anyOn A (edge false) := by simp [anyOn,edge]
    have bbot : ¬ anyOn B (edge false) := by simp [anyOn,edge]
    cases a <;> simp [probe,hz,ax,bx,atp,btp,atop,btop,abot,bbot]
  | true =>
    have hf : T (edge false) ≠ R z := by simp [ends,hz]
    have ax := (off ha x d).1 hz
    have bx := (off hb x d).1 hz
    have af := (off ha _ hf).1 hz
    have bf := (off hb _ hf).1 hz
    have atop : allOn A (edge true) := fun _ _ => rfl
    have btop : allOn B (edge true) := fun _ _ => rfl
    cases a <;> simp [probe,hz,ax,bx,af,bf,atop,btop]

/-- Exact characterization with both support restrictions imposed on one
monotone signal simultaneously. Covers constant and nonconstant roots. -/
theorem exists_iff (ends : ∀ a, T (edge a) = a)
    (mono : ∀ z z', sub z z' → R z = true → R z' = true) :
    (∃ g, uses A B g ∧ rising g ∧ blocks T R g) ↔
    certifies T R A ∧ certifies T R B := by
  constructor
  · rintro ⟨_, hg, _, h⟩
    exact necessary ends hg h
  · rintro ⟨ha,hb⟩
    exact ⟨probe R A B, visible, positive mono, sufficient ends ha hb⟩

#print axioms corner
#print axioms exists_iff
end Host
