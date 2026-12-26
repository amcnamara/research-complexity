import Std

/- General two-group selector lemma. Need p e says that data bit e
is determined by a partial choice from p. Bad y e says that this item
would witness a violation in table y. The implemented lower branch
uses only the coordinates named by e. -/
namespace Boundary

variable {I J E Y : Type}

structure Word (I J E : Type) where
  data : E → Prop
  port : I → Bool → J → Bool → Prop

abbrev StringOfBits (J : Type) := Bool → J → Bool

def le (x z : Word I J E) :=
  (∀ e, x.data e → z.data e) ∧
  ∀ i a j s, x.port i a j s → z.port i a j s

structure Model (I J E Y : Type) where
  uses : E → I → Bool → Prop
  bad : Y → E → Prop
  read : I → StringOfBits J → Y
  hits : ∀ p : I → Bool, ∀ y : Y,
    ∃ e, (∀ i a, uses e i a → p i = a) ∧ bad y e

variable (m : Model I J E Y)

def ready (x : Word I J E) (i : I) (a : Bool) :=
  ∀ j, ∃ s, x.port i a j s

def guard (x : Word I J E) := ∃ i, ∀ a, ready x i a

def lower (x : Word I J E) :=
  ∀ e, x.data e ∨ ∃ i a, m.uses e i a ∧ ready x i a

def supports (x : Word I J E) (r : I) (w : StringOfBits J) :=
  ∀ a j, x.port r a j (w a j)

def upper (x : Word I J E) :=
  ∃ r, (∀ a, ready x r a) ∧
    ((∃ a j, x.port r a j false ∧ x.port r a j true) ∨
     ∃ w, supports x r w ∧ ∃ e, x.data e ∧ m.bad (m.read r w) e)

def out (x : Word I J E) := upper m x ∨ (lower m x ∧ ¬ guard x)

theorem positive {x z : Word I J E} (h : le x z) :
    (upper m x → upper m z) ∧ (lower m x → lower m z) := by
  have inc : ∀ i a, ready x i a → ready z i a := by
    intro i a p j
    obtain ⟨s,u⟩ := p j
    exact ⟨s,h.2 _ _ _ _ u⟩
  constructor
  · rintro ⟨r,f,p⟩
    refine ⟨r,fun a => inc _ _ (f a),?_⟩
    rcases p with ⟨a,t,u,v⟩ | ⟨w,c,e,d,b⟩
    · exact Or.inl ⟨a,t,h.2 _ _ _ _ u,h.2 _ _ _ _ v⟩
    · exact Or.inr ⟨w,fun _ _ => h.2 _ _ _ _ (c _ _),e,h.1 _ d,b⟩
  · intro p e
    rcases p e with d | ⟨i,a,u,f⟩
    · exact Or.inl (h.1 _ d)
    · exact Or.inr ⟨i,a,u,inc _ _ f⟩

theorem total {x z : Word I J E} (h : le x z) (yes : out m x) : out m z := by
  classical
  rcases yes with a | ⟨lo,ng⟩
  · exact Or.inl ((positive m h).1 a)
  by_cases g : guard z
  · obtain ⟨r,f⟩ := g
    have holes : ∀ i, ∃ a, ¬ ready x i a :=
      fun i => Classical.byContradiction fun no =>
        ng ⟨i,fun a => Classical.byContradiction fun e => no ⟨a,e⟩⟩
    let p : I → Bool := fun i => Classical.choose (holes i)
    have hp : ∀ i, ¬ ready x i (p i) := fun i => Classical.choose_spec (holes i)
    let w : StringOfBits J := fun a j => Classical.choose (f a j)
    have hw : supports z r w := fun a j => Classical.choose_spec (f a j)
    obtain ⟨e,forces,bad⟩ := m.hits p (m.read r w)
    have d : x.data e := by
      rcases lo e with bit | ⟨i,a,u,c⟩
      · exact bit
      · rw [← forces i a u] at c
        exact False.elim (hp i c)
    exact Or.inl ⟨r,f,Or.inr ⟨w,hw,e,h.1 _ d,bad⟩⟩
  · exact Or.inr ⟨(positive m h).2 lo,g⟩

variable (p : I → Bool) (W : I → StringOfBits J) (y : Y)

def left : Word I J E :=
  ⟨fun e => ∀ i a, m.uses e i a → p i = a,
   fun i a j s => p i ≠ a ∧ W i a j = s⟩

def right : Word I J E :=
  ⟨fun e => ¬ m.bad y e, fun i a j s => W i a j = s⟩

theorem accepts (j : J) : out m (left m p W) := by
  classical
  refine Or.inr ⟨?_,?_⟩
  · intro e
    by_cases h : ∃ i a, m.uses e i a ∧ p i ≠ a
    · obtain ⟨i,a,u,ne⟩ := h
      exact Or.inr ⟨i,a,u,fun _ => ⟨_,ne,rfl⟩⟩
    · exact Or.inl fun i a u => Classical.byContradiction fun ne => h ⟨i,a,u,ne⟩
  · rintro ⟨i,f⟩
    obtain ⟨_,ne,_⟩ := f (p i) j
    exact ne rfl

theorem rejects (r : I) (same : ∀ i, m.read i (W i) = y) :
    ¬ out m (right m W y) := by
  rintro (⟨i,_,h⟩ | ⟨_,ng⟩)
  · rcases h with ⟨a,j,u,v⟩ | ⟨w,c,e,no,yes⟩
    · exact Bool.noConfusion ((Eq.symm u).trans v)
    · have ident : W i = w := funext fun a => funext (c a)
      rw [← ident,same] at yes
      exact no yes
  · exact ng ⟨r,fun _ _ => ⟨_,rfl⟩⟩

theorem witness (e : E) (pos : (left m p W).data e)
    (neg : ¬ (right m W y).data e) :
    (∀ i a, m.uses e i a → p i = a) ∧ m.bad y e :=
  ⟨pos,Classical.byContradiction neg⟩

theorem portOrder (i : I) (a : Bool) (j : J) (s : Bool)
    (h : (left m p W).port i a j s) : (right m W y).port i a j s := h.2

#print axioms positive
#print axioms total
#print axioms accepts
#print axioms rejects
#print axioms witness
#print axioms portOrder
end Boundary
