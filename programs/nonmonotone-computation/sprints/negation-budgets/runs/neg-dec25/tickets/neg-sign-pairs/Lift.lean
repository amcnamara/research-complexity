import Std

/- A support is its characteristic predicate. J indexes the independent
pairs, I the block inputs, K all other inputs, and V the color classes. -/
namespace ColoredLift

abbrev Bits (I : Type) := I → Prop
variable {I K J V : Type}

def sub (x y : Bits I) := ∀ i, x i → y i

structure Word (I K J : Type) where
  raw : Bits I
  rest : Bits K
  port : J → Bool → Prop

def le (z w : Word I K J) :=
  sub z.raw w.raw ∧ sub z.rest w.rest ∧ ∀ j b, z.port j b → w.port j b

def onPair (z : Word I K J) (j : J) := z.port j false ∧ z.port j true
def conflict (z : Word I K J) := ∃ j, onPair z j

structure Split (I K J V : Type) where
  label : J → Bool → Bits I
  cell : V → Bits I → Prop
  high : Bits I → Prop
  parent : Bits I → Bits K → Prop
  child : V → Bits I → Bits K → Prop
  inc : ∀ x y d e, sub x y → sub d e → parent x d → parent y e
  pos : ∀ c x y d e, sub x y → sub d e → child c x d → child c y e
  exactHigh : ∀ x, high x ↔ ∃ j, sub (label j false) x ∧ sub (label j true) x
  separate : ∀ c x y, cell c x → cell c y → x ≠ y →
    ∃ j, (label j false = x ∧ label j true = y) ∨
         (label j false = y ∧ label j true = x)
  cover : ∀ x d, parent x d → ¬ high x → ∃ c, cell c x
  agrees : ∀ c x d, cell c x → (child c x d ↔ parent x d)

variable (s : Split I K J V)

def enc (x : Bits I) (d : Bits K) : Word I K J :=
  ⟨x,d,fun j b => sub (s.label j b) x⟩

def tag (z : Word I K J) (x : Bits I) :=
  sub x z.raw ∧ ∀ j b, s.label j b = x → z.port j b

def live (z : Word I K J) (c : V) := ∃ x, s.cell c x ∧ tag s z x

def readCell (z : Word I K J) (c : V) : Bits I := fun i =>
  ∃ x, s.cell c x ∧ tag s z x ∧ x i

def raised (z : Word I K J) : Bits I := fun i =>
  z.raw i ∨ ∃ j b, onPair z j ∧ s.label j b i

def upper (z : Word I K J) :=
  s.high (raised s z) ∧ s.parent (raised s z) z.rest

def lower (z : Word I K J) :=
  ∃ c, live s z c ∧ s.child c (readCell s z c) z.rest

def out (z : Word I K J) := upper s z ∨ (lower s z ∧ ¬ conflict z)

theorem unique (z : Word I K J) (lo : ¬ conflict z) (c : V) (x : Bits I)
    (hx : s.cell c x) (tx : tag s z x) : readCell s z c = x := by
  funext i
  apply propext
  constructor
  · rintro ⟨y,hy,ty,yi⟩
    by_cases eq : x = y
    · exact eq.symm ▸ yi
    obtain ⟨j,h | h⟩ := s.separate c x y hx hy eq
    · exact False.elim (lo ⟨j,tx.2 _ _ h.1,ty.2 _ _ h.2⟩)
    · exact False.elim (lo ⟨j,ty.2 _ _ h.1,tx.2 _ _ h.2⟩)
  · exact fun h => ⟨x,hx,tx,h⟩

theorem lowerTrue (z : Word I K J) (lo : ¬ conflict z) (h : lower s z) :
    s.parent z.raw z.rest := by
  obtain ⟨c,⟨x,hx,tx⟩,yes⟩ := h
  rw [unique s z lo c x hx tx] at yes
  exact s.inc _ _ _ _ tx.1 (fun _ h => h) ((s.agrees c x z.rest hx).mp yes)

theorem triggered (z : Word I K J) (hi : conflict z) : s.high (raised s z) := by
  obtain ⟨j,hj⟩ := hi
  exact (s.exactHigh _).mpr ⟨j, fun _ h => Or.inr ⟨j,false,hj,h⟩,
    fun _ h => Or.inr ⟨j,true,hj,h⟩⟩

theorem ordered (z w : Word I K J) (h : le z w) :
    (upper s z → upper s w) ∧ (lower s z → lower s w) := by
  have r : sub (raised s z) (raised s w) := by
    rintro i (p | ⟨j,b,hj,p⟩)
    · exact Or.inl (h.1 _ p)
    · exact Or.inr ⟨j,b,⟨h.2.2 _ _ hj.1,h.2.2 _ _ hj.2⟩,p⟩
  have t : ∀ x, tag s z x → tag s w x :=
    fun _ p => ⟨fun _ e => h.1 _ (p.1 _ e),fun _ _ e => h.2.2 _ _ (p.2 _ _ e)⟩
  constructor
  · rintro ⟨a,b⟩
    obtain ⟨j,p,q⟩ := (s.exactHigh _).mp a
    exact ⟨(s.exactHigh _).mpr ⟨j,fun _ e => r _ (p _ e),fun _ e => r _ (q _ e)⟩,
      s.inc _ _ _ _ r h.2.1 b⟩
  · rintro ⟨c,⟨x,hx,tx⟩,yes⟩
    refine ⟨c,⟨x,hx,t _ tx⟩,s.pos _ _ _ _ _ ?_ h.2.1 yes⟩
    rintro i ⟨y,hy,ty,p⟩
    exact ⟨y,hy,t _ ty,p⟩

theorem total (z w : Word I K J) (h : le z w) (yes : out s z) : out s w := by
  rcases yes with a | ⟨b,lo⟩
  · exact Or.inl ((ordered s z w h).1 a)
  · by_cases hi : conflict w
    · exact Or.inl ⟨triggered s w hi, s.inc _ _ _ _ (fun _ a => Or.inl (h.1 _ a))
        h.2.1 (lowerTrue s z lo b)⟩
    · exact Or.inr ⟨(ordered s z w h).2 b,hi⟩

theorem recover (x : Bits I) (d : Bits K) : out s (enc s x d) ↔ s.parent x d := by
  have raisedEq : raised s (enc s x d) = x := by
    funext i
    apply propext
    refine ⟨?_,Or.inl⟩
    rintro (p | ⟨j,b,h,p⟩)
    · exact p
    · cases b
      · exact h.1 _ p
      · exact h.2 _ p
  constructor
  · rintro (⟨_,p⟩ | ⟨b,lo⟩)
    · rw [raisedEq] at p
      exact p
    · exact lowerTrue s _ lo b
  · intro yes
    by_cases hi : s.high x
    · left
      unfold upper
      rw [raisedEq]
      exact ⟨hi,yes⟩
    · have lo : ¬ conflict (enc s x d) := fun h => hi ((s.exactHigh x).mpr h)
      obtain ⟨c,hc⟩ := s.cover x d yes hi
      have tx : tag s (enc s x d) x :=
        ⟨fun _ h => h,fun j b e => show sub (s.label j b) x from e.symm ▸
          (show sub x x from fun _ h => h)⟩
      refine Or.inr ⟨⟨c,⟨x,hc,tx⟩,?_⟩,lo⟩
      rw [unique s _ lo c x hc tx]
      exact (s.agrees _ _ _ hc).mpr yes

#print axioms unique
#print axioms lowerTrue
#print axioms triggered
#print axioms ordered
#print axioms total
#print axioms recover
end ColoredLift
