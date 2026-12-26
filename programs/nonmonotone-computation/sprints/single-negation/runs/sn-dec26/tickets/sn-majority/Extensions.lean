import Std

/- Independent-port arguments of controls.md (12) and (13).
   Charge gates and prove the padding counts separately. -/
namespace Extensions

abbrev Word (I : Type) := I → Prop
abbrev Bit (I : Type) := Word I → Prop
variable {I J K : Type}

def le (x y : Word I) := ∀ i, x i → y i
def positive (g : Bit I) := ∀ x y, le x y → g x → g y

/-- Any low cover by lower images suffices for an arbitrary total completion.
    In (12) use a singleton cover replacing the repeated block by zero. -/
theorem completion (C L U F : Bit J) (total : positive F)
    (frozen : ∀ y, F y ↔ L y ∨ (U y ∧ ¬C y))
    (E : Word I → Word J) (R : K → Word I → Word J)
    (lower : ∀ k x, le (R k x) (E x))
    (low : ∀ k x, ¬C (R k x))
    (cover : ∀ x, ¬C (E x) → ∃ k, R k x = E x) (x : Word I) :
    F (E x) ↔ L (E x) ∨ ∃ k, U (R k x) := by
  constructor
  · intro yes
    rcases (frozen _).mp yes with a | ⟨b,c⟩
    · exact .inl a
    obtain ⟨k,e⟩ := cover x c
    exact .inr ⟨k,by rw [e]; exact b⟩
  rintro (a | ⟨k,b⟩)
  · exact (frozen _).mpr (.inl a)
  exact total _ _ (lower k x) ((frozen _).mpr (.inr ⟨b,low k x⟩))

inductive Label (I : Type)
  | zero
  | one
  | var (i : I)

variable (D : J → Label I) (C : Bit J)

def encode (x : Word I) (j : J) :=
  match D j with
  | .zero => False
  | .one => True
  | .var i => x i

def lower (y : Word J) (i : I) : Prop :=
  ∀ j, D j = .one ∨ D j = .var i → y j

def upper (y : Word J) (i : I) : Prop :=
  ∃ j, (D j = .zero ∨ D j = .var i) ∧ y j

def read (y : Word J) (i : I) : Prop :=
  lower D y i ∨ (C y ∧ upper D y i)

theorem monotoneRead (pos : positive C) (y z : Word J) (ord : le y z) :
    le (read D C y) (read D C z) := by
  intro i on
  rcases on with h | ⟨cy,j,p,h⟩
  · exact .inl (fun j a => ord j (h j a))
  exact .inr ⟨pos _ _ ord cy,j,p,ord j h⟩

theorem inverse (used : ∀ i, ∃ j, D j = .var i) (x : Word I) :
    read D C (encode D x) = x := by
  funext i
  apply propext
  constructor
  · intro on
    rcases on with h | ⟨_,j,(zero | v),hit⟩
    · obtain ⟨j,hj⟩ := used i
      simpa only [encode,hj] using h j (.inr hj)
    · simp [encode,zero] at hit
    · simpa only [encode,v] using hit
  intro yes
  apply Or.inl
  intro j eq
  rcases eq with one | v
  · simp [encode,one]
  · simpa only [encode,v] using yes

/-- Correctness off the code uses only the positive comparison on all ports,
    its agreement on the code and the endpoint values of the original test. -/
theorem guard (T : Bit I) (pos : positive C)
    (bottom : ¬T (fun _ => False)) (top : T (fun _ => True))
    (project : ∀ x, T x ↔ C (encode D x)) (y : Word J) :
    T (read D C y) ↔ C y := by
  constructor
  · intro yes
    apply Classical.byContradiction
    intro off
    have good : ∀ j, D j = .one → y j := by
      intro j hj
      apply Classical.byContradiction
      intro bad
      have e : read D C y = (fun _ => False) := by
        funext i
        apply propext
        exact ⟨fun a => a.elim (fun l => bad (l j (.inl hj))) (fun r => off r.1),
          False.elim⟩
      rw [e] at yes
      exact bottom yes
    have below : le (encode D (read D C y)) y := by
      intro j on
      cases h : D j with
      | zero => simp [encode,h] at on
      | one => exact good j h
      | var i =>
        have a : read D C y i := by simpa only [encode,h] using on
        exact a.elim (fun l => l j (.inr h)) (fun r => False.elim (off r.1))
    exact off (pos _ _ below ((project _).mp yes))
  intro cy
  by_cases no : ∀ j, D j = .zero → ¬y j
  · apply (project _).mpr
    apply pos _ _ _ cy
    intro j yes
    cases h : D j with
    | zero => exact False.elim (no j h yes)
    | one => simp [encode,h]
    | var i =>
      simp only [encode,h]
      exact .inr ⟨cy,j,.inr h,yes⟩
  have e : read D C y = (fun _ => True) := by
    funext i
    apply propext
    refine ⟨fun _ => trivial,fun _ => .inr ⟨cy,?_⟩⟩
    apply Classical.byContradiction
    intro absent
    exact no (fun j hj hit => absent ⟨j,.inl hj,hit⟩)
  rw [e]
  exact top

/-- Pointwise substitutability for one cell. -/
def switched (A B G : Prop) := A ∨ (B ∧ ¬G)

theorem substitute {A B G P Q T : Prop}
    (agree : ¬A → B → P → ¬Q → (G ↔ T)) :
    (Q ∨ (P ∧ switched A B G)) ↔ (Q ∨ (P ∧ switched A B T)) := by
  by_cases q : Q
  · simp [q]
  by_cases p : P
  · by_cases a : A
    · simp [switched,a]
    by_cases b : B
    · rw [agree a b p q]
    simp [switched,b]
  simp [p]

/-- A full accepting row or rejecting column need only be supplied on
    the points where the frozen branches differ. -/
theorem combine {A B G : Prop} (P : I → Prop) (Q : J → Prop) (T : I → J → Prop)
    (agree : ∀ i j, ¬A → B → P i → ¬Q j → (G ↔ T i j))
    (yes : ¬A → B → ¬G → ∃ i, P i)
    (no : ¬A → B → G → ∃ j, ¬Q j) :
    switched A B G ↔
      A ∨ (B ∧ ∃ i, ∀ j, Q j ∨ (P i ∧ switched A B (T i j))) := by
  constructor
  · intro h
    by_cases a : A
    · exact .inl a
    obtain ⟨b,g⟩ := Or.resolve_left h a
    obtain ⟨i,p⟩ := yes a b g
    exact .inr ⟨b,i,fun j => (substitute (agree i j)).mp (.inr ⟨p,h⟩)⟩
  rintro (a | ⟨b,i,all⟩)
  · exact .inl a
  by_cases a : A
  · exact .inl a
  refine .inr ⟨b,fun g => ?_⟩
  obtain ⟨j,q⟩ := no a b g
  have h := (Or.resolve_left ((substitute (agree i j)).mpr (all j)) q).2
  exact (Or.resolve_left h a).2 g

/-- Correction lists can vary per cell. The two bounds follow from
    monotonicity on deleted and inserted words, respectively. -/
theorem correction {A B G P Q T L U : Prop}
    (aboveA : A → L) (belowF : L → switched A B G)
    (aboveF : switched A B G → U) (belowB : U → B)
    (inserted : ¬A → B → P → ¬Q → G → ¬T → ¬U)
    (deleted : ¬A → B → P → ¬Q → ¬G → T → L) :
    (Q ∨ (P ∧ switched A B G)) ↔ (Q ∨ (P ∧ switched L U T)) := by
  constructor
  · rintro (q | ⟨p,h⟩)
    · exact .inl q
    by_cases q : Q
    · exact .inl q
    refine .inr ⟨p,?_⟩
    by_cases a : A
    · exact .inl (aboveA a)
    obtain ⟨b,g⟩ := Or.resolve_left h a
    by_cases t : T
    · exact .inl (deleted a b p q g t)
    exact .inr ⟨aboveF h,t⟩
  rintro (q | ⟨p,h⟩)
  · exact .inl q
  by_cases q : Q
  · exact .inl q
  refine .inr ⟨p,?_⟩
  rcases h with l | ⟨u,t⟩
  · exact belowF l
  by_cases a : A
  · exact .inl a
  exact .inr ⟨belowB u,fun g => inserted a (belowB u) p q g t u⟩

#print axioms correction
#print axioms substitute
#print axioms combine
#print axioms completion
#print axioms monotoneRead
#print axioms inverse
#print axioms guard
end Extensions
