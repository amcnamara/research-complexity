import Std

/- The pair bits and data bits are independent. A word is its predicate
of present coordinates. No finite-cardinality hypothesis is needed here. -/
namespace PairGuard

abbrev Word (I : Type) := I → Prop

structure Input (I J : Type) where
  data : Word I
  port : J → Bool → Prop

variable {I J K : Type}

def below (x y : Word I) := ∀ i, x i → y i
def le (x y : Input I J) :=
  below x.data y.data ∧ ∀ j b, x.port j b → y.port j b

def conflict (x : Input I J) := ∃ j, x.port j false ∧ x.port j true

def fill (x : Input I J) (j : J) : Input I J :=
  ⟨x.data, fun k b => x.port k b ∨ k = j⟩

def uses (A B : Input I J → Prop) (x : Input I J) :=
  A x ∨ (B x ∧ ¬ conflict x)

/-- Exact positive expression. The monotonicity assumption includes the
step from x to every independent completion of a pair. -/
theorem eliminate (A B : Input I J → Prop)
    (ordered : ∀ x, A x → B x)
    (rising : ∀ x y, le x y → uses A B x → uses A B y)
    (x : Input I J) :
    uses A B x ↔ B x ∧ ∀ j, A (fill x j) := by
  constructor
  · intro yes
    constructor
    · exact yes.elim (ordered x) And.left
    · intro j
      have high : conflict (fill x j) := ⟨j, Or.inr rfl, Or.inr rfl⟩
      exact (rising x (fill x j) ⟨fun _ h => h, fun _ _ h => Or.inl h⟩ yes).elim
        id (fun h => False.elim (h.2 high))
  · rintro ⟨up,all⟩
    by_cases h : conflict x
    · obtain ⟨j,a,b⟩ := h
      have eq : fill x j = x := by
        have ports : (fun k t => x.port k t ∨ k = j) = x.port := by
          funext k t
          apply propext
          refine ⟨fun h => ?_, Or.inl⟩
          rcases h with p | rfl
          · exact p
          · cases t <;> assumption
        cases x
        exact congrArg (Input.mk _) ports
      exact Or.inl (eq ▸ all j)
    · exact Or.inr ⟨up,h⟩

/- Necessity for encoding with independent pairs plus any auxiliary data. -/
structure Section (G : Word I → Prop) (E : Word I → Input K J)
    (D : Input K J → Word I) : Prop where
  enc : ∀ x y, below x y → le (E x) (E y)
  dec : ∀ z w, le z w → below (D z) (D w)
  retract : ∀ x, D (E x) = x
  guard : ∀ z, G (D z) ↔ conflict z

def atom (j : J) : Input K J := ⟨fun _ => False, fun e _ => e = j⟩
def unit (i : I) : Word I := fun t => t = i
def pair (i j : I) : Word I := fun t => t = i ∨ t = j

def join (E : Word I → Input K J) (x : Word I) : Input K J :=
  ⟨fun u => ∃ i, x i ∧ (E (unit i)).data u,
   fun e b => ∃ i, x i ∧ (E (unit i)).port e b⟩

def minimal (G : Word I → Prop) (x : Word I) :=
  G x ∧ ∀ y, below y x → G y → y = x

/-- Every true support has a true subsupport of size at most two.
Only decoding singleton inputs from below is used for the join step. -/
theorem width {G : Word I → Prop} {E : Word I → Input K J}
    {D : Input K J → Word I} (s : Section G E D)
    (mono : ∀ x y, below x y → G x → G y)
    (x : Word I) (yes : G x) :
    ∃ i j, below (pair i j) x ∧ G (pair i j) := by
  have cover : below x (D (join E x)) := by
    intro i hi
    have sub : le (E (unit i)) (join E x) :=
      ⟨fun _ h => ⟨i,hi,h⟩, fun _ _ h => ⟨i,hi,h⟩⟩
    exact s.dec _ _ sub i (by rw [s.retract]; rfl)
  obtain ⟨e,⟨i,hi,p⟩,⟨j,hj,q⟩⟩ := (s.guard _).mp (mono _ _ cover yes)
  refine ⟨i,j,?_,?_⟩
  · rintro t (rfl | rfl) <;> assumption
  · rw [← s.retract (pair i j), s.guard]
    exact ⟨e, (s.enc (unit i) (pair i j) (fun _ h => Or.inl h)).2 e false p,
      (s.enc (unit j) (pair i j) (fun _ h => Or.inr h)).2 e true q⟩

/-- Each minimal support has its own purely conflicting word. -/
theorem charge {G : Word I → Prop} {E : Word I → Input K J}
    {D : Input K J → Word I} (s : Section G E D)
    (x : Word I) (hx : minimal G x) : ∃ j, D (atom j) = x := by
  have hg : G (D (E x)) := by rw [s.retract]; exact hx.1
  obtain ⟨j,p,q⟩ := (s.guard _).mp hg
  have sub : le (atom j) (E x) := by
    refine ⟨fun _ h => False.elim h, ?_⟩
    rintro e b h
    change e = j at h
    subst e
    cases b <;> assumption
  refine ⟨j,hx.2 _ ?_ ((s.guard _).mpr ⟨j,rfl,rfl⟩)⟩
  have h := s.dec _ _ sub
  rw [s.retract] at h
  exact h

/- Sufficiency. Labels may repeat and a singleton has two equal labels. -/
variable (a : J → Bool → I)

def encode (x : Word I) : Input I J := ⟨x,fun j b => x (a j b)⟩

def decode (z : Input I J) : Word I := fun i =>
  (z.data i ∧ ∀ j b, a j b = i → z.port j b) ∨
  ∃ j b, a j b = i ∧ z.port j false ∧ z.port j true

def graph (x : Word I) := ∃ j, x (a j false) ∧ x (a j true)

theorem construct : Section (graph a) (encode a) (decode a) := by
  constructor
  · exact fun _ _ sub => ⟨sub,fun _ _ h => sub _ h⟩
  · intro z w sub i hi
    rcases hi with ⟨h,f⟩ | ⟨j,b,e,p,q⟩
    · exact Or.inl ⟨sub.1 _ h,fun j b e => sub.2 _ _ (f j b e)⟩
    · exact Or.inr ⟨j,b,e,sub.2 _ _ p,sub.2 _ _ q⟩
  · intro x
    funext i
    apply propext
    constructor
    · rintro (⟨h,_⟩ | ⟨j,b,rfl,p,q⟩)
      · exact h
      · cases b <;> assumption
    · intro h
      exact Or.inl ⟨h,fun j b e => show x (a j b) from e.symm ▸ h⟩
  · intro z
    constructor
    · rintro ⟨j,p,q⟩
      rcases p with ⟨_,u⟩ | ⟨e,_,_,h⟩
      · rcases q with ⟨_,v⟩ | ⟨e,_,_,h⟩
        · exact ⟨j,u j false rfl,v j true rfl⟩
        · exact ⟨e,h⟩
      · exact ⟨e,h⟩
    · rintro ⟨j,p,q⟩
      exact ⟨j,Or.inr ⟨j,false,rfl,p,q⟩,Or.inr ⟨j,true,rfl,p,q⟩⟩

#print axioms eliminate
#print axioms width
#print axioms charge
#print axioms construct
end PairGuard
