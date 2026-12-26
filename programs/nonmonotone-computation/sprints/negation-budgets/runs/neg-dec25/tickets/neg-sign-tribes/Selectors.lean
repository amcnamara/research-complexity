import Std

/- Logical interface of the formula example. Indices are parts I,
vertices within a part V, columns within a group J, and colors Q.
The hypotheses on the decoder include no randomness. -/
namespace Selectors

abbrev Signs (V J : Type) := V → J → Bool
abbrev Table (I V Q : Type) := I → V → Q

structure Word (I V J : Type) where
  edge : I → V → I → V → Prop
  port : I → V → J → Bool → Prop

variable {I V J Q : Type}
variable (D : I → Signs V J → Table I V Q)

def le (x y : Word I V J) :=
  (∀ i a j b, x.edge i a j b → y.edge i a j b) ∧
  ∀ i a t s, x.port i a t s → y.port i a t s

def ready (x : Word I V J) (i : I) (a : V) :=
  ∀ t, ∃ s, x.port i a t s

def guard (x : Word I V J) := ∃ i, ∀ a, ready x i a

def lower (x : Word I V J) :=
  ∀ i a j b, i ≠ j → ready x i a ∨ ready x j b ∨ x.edge i a j b

def supports (x : Word I V J) (r : I) (w : Signs V J) :=
  ∀ a t, x.port r a t (w a t)

def upper (x : Word I V J) :=
  ∃ r, (∀ a, ready x r a) ∧
    ((∃ a t, x.port r a t false ∧ x.port r a t true) ∨
     ∃ w, supports x r w ∧ ∃ i a j b, i ≠ j ∧ x.edge i a j b ∧ D r w i a = D r w j b)

def out (x : Word I V J) := upper D x ∨ (lower x ∧ ¬ guard x)

theorem branches {x y : Word I V J} (h : le x y) :
    (upper D x → upper D y) ∧ (lower x → lower y) := by
  have inc : ∀ i a, ready x i a → ready y i a := by
    intro i a p t
    obtain ⟨s,u⟩ := p t
    exact ⟨s,h.2 _ _ _ _ u⟩
  constructor
  · rintro ⟨r,f,p⟩
    refine ⟨r,fun a => inc _ _ (f a),?_⟩
    rcases p with ⟨a,t,u,v⟩ | ⟨w,c,i,a,j,b,e,z,eq⟩
    · exact Or.inl ⟨a,t,h.2 _ _ _ _ u,h.2 _ _ _ _ v⟩
    · exact Or.inr ⟨w,fun _ _ => h.2 _ _ _ _ (c _ _),i,a,j,b,e,h.1 _ _ _ _ z,eq⟩
  · intro p i a j b e
    exact (p i a j b e).imp (inc i a) (Or.imp (inc j b) (h.1 _ _ _ _))

theorem total (collision : ∀ f : I → Q, ∃ i j, i ≠ j ∧ f i = f j)
    {x y : Word I V J} (h : le x y) (yes : out D x) : out D y := by
  classical
  rcases yes with high | ⟨lo,ng⟩
  · exact Or.inl ((branches D h).1 high)
  by_cases g : guard y
  · obtain ⟨r,f⟩ := g
    have holes : ∀ i, ∃ a, ¬ ready x i a :=
      fun i => Classical.byContradiction fun hf =>
        ng ⟨i,fun a => Classical.byContradiction fun e => hf ⟨a,e⟩⟩
    let p : I → V := fun i => Classical.choose (holes i)
    have hp : ∀ i, ¬ ready x i (p i) := fun i => Classical.choose_spec (holes i)
    let w : Signs V J := fun a t => Classical.choose (f a t)
    have hw : supports y r w := fun a t => Classical.choose_spec (f a t)
    obtain ⟨i,j,e,c⟩ := collision (fun i => D r w i (p i))
    have xy := ((lo i (p i) j (p j) e).resolve_left (hp i)).resolve_left (hp j)
    exact Or.inl ⟨r,f,Or.inr ⟨w,hw,i,p i,j,p j,e,h.1 _ _ _ _ xy,c⟩⟩
  · exact Or.inr ⟨(branches D h).2 lo,g⟩

variable (p : I → V) (W : I → Signs V J) (y : Table I V Q)

def alice : Word I V J where
  edge i a j b := i ≠ j ∧ p i = a ∧ p j = b
  port i a t s := p i ≠ a ∧ W i a t = s

def bob : Word I V J where
  edge i a j b := i ≠ j ∧ y i a ≠ y j b
  port i a t s := W i a t = s

theorem accepts (t : J) : out D (alice p W) := by
  refine Or.inr ⟨?_,?_⟩
  · intro i a j b e
    by_cases u : p i = a
    · by_cases v : p j = b
      · exact Or.inr (Or.inr ⟨e,u,v⟩)
      · exact Or.inr (Or.inl fun k => ⟨_,v,rfl⟩)
    · exact Or.inl fun k => ⟨_,u,rfl⟩
  · rintro ⟨i,h⟩
    obtain ⟨_,u,_⟩ := h (p i) t
    exact u rfl

theorem rejects (r : I) (same : ∀ i, D i (W i) = y) : ¬ out D (bob W y) := by
  rintro (⟨i,_,h⟩ | ⟨_,ng⟩)
  · rcases h with ⟨a,t,u,v⟩ | ⟨w,hw,j,a,k,b,_,⟨_,ne⟩,eq⟩
    · exact Bool.noConfusion ((Eq.symm u).trans v)
    · have ident : W i = w := funext fun c => funext (hw c)
      rw [← ident, same] at eq
      exact ne eq
  · exact ng ⟨r,fun _ _ => ⟨_,rfl⟩⟩

theorem portOrder (i : I) (a : V) (t : J) (s : Bool)
    (h : (alice p W).port i a t s) : (bob W y).port i a t s := h.2

#print axioms branches
#print axioms total
#print axioms accepts
#print axioms rejects
#print axioms portOrder
end Selectors
