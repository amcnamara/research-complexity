import Guard

namespace PairedEdges
variable {I : Type}

abbrev Row (I : Type) := I → Bool

def zero : Row I := fun _ => false
@[simp] theorem zero_bit (i : I) : zero i = false := rfl

structure Payload (I : Type) where
  even : Row I
  odd : Row I
  before : Row I
  guard : Row I
  x : Row I
  y : Row I

def evenState (d g : Row I) : Payload I := ⟨d,zero,g,zero,zero,zero⟩
def oddState (d g x y : Row I) : Payload I := ⟨zero,d,zero,g,x,y⟩

/-- The cap and matching slots share one truth table. -/
theorem reject (test b c b' c' : Bool) :
    (b' = false ∧ c' = (b && !c) ∧ b = test ∧ c = c') ↔
    (test = false ∧ b = false ∧ c = false ∧ b' = false ∧ c' = false) :=
  WideGuard.stop _ _ _ _ _

/-- If the successor has already forced the head, the six predecessor
    banks together with a slot per equality test constrain the tail. -/
def accepts (F G H K : Row I → Row I) (pi : I → I) (late : Bool)
    (u v : Payload I) : Prop :=
  late = false ∧ u.even = F v.odd ∧ u.odd = v.even ∧ u.before = G v.odd ∧
  u.guard = G v.even ∧ u.x = H v.even ∧ u.y = K v.even ∧
  ∀ i, (v.y i ^^ v.x (pi i)) = false

variable (F G H K : Row I → Row I) (pi : I → I)
    (late : Bool) (prev d g x y after : Row I)

theorem entry (gzero : G zero = zero) (hzero : H zero = zero) (kzero : K zero = zero) :
    accepts F G H K pi late (evenState prev g) (oddState d g x y) ↔
      late = false ∧ prev = F d ∧ g = G d ∧ y = x ∘ pi := by
  simp [accepts,evenState,oddState,gzero,hzero,kzero,funext_iff]

theorem leave (fzero : F zero = zero) (gzero : G zero = zero) :
    accepts F G H K pi late (oddState d g x y) (evenState d after) ↔
      late = false ∧ g = G d ∧ x = H d ∧ y = K d := by
  simp [accepts,evenState,oddState,fzero,gzero]

theorem initial (fzero : F zero = zero) (gzero : G zero = zero) (hzero : H zero = zero) (kzero : K zero = zero) :
    accepts F G H K pi false (evenState zero zero) (evenState zero after) := by
  simp [accepts,evenState,fzero,gzero,hzero,kzero]

#print axioms entry
#print axioms leave
#print axioms initial
#print axioms reject
end PairedEdges
