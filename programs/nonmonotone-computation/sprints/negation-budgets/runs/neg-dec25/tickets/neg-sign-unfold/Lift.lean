import Std

/-! A source-dependent lift. All lower reconstructions are below all upper
    ones, but none has to decode every original word. -/
namespace GuardLift

abbrev Word (I : Type) := I → Prop
variable {I J D U : Type}

def le (x y : Word I) := ∀ i, x i → y i
def up (f : Word I → Prop) := ∀ x y, le x y → f x → f y
def pos (f : Word I → Word J) := ∀ x y, le x y → le (f x) (f y)
def value (A B G : Word I → Prop) (x : Word I) := A x ∨ (B x ∧ ¬ G x)

variable (A B G : Word I → Prop) (W : Word J → Prop)
variable (R : D → Word J → Word I) (S : U → Word J → Word I)
variable (raw : Word J → Word I)

def middle (z : Word J) :=
  (∀ j, A (S j z)) ∨ ((∃ i, B (R i z)) ∧ ¬ W z)

def result (z : Word J) :=
  A (raw z) ∨ (B (raw z) ∧ middle A B W R S z)

theorem middleUp
    (aUp : up A) (bUp : up B) (total : up (value A B G))
    (left : ∀ i, pos (R i)) (right : ∀ j, pos (S j))
    (cross : ∀ i j z, le (R i z) (S j z))
    (lo : ∀ i z, G (R i z) → W z) (hi : ∀ j z, W z → G (S j z)) :
    up (middle A B W R S) := by
  classical
  rintro x y xy (all | ⟨⟨i,yes⟩,off⟩)
  · exact Or.inl (fun j => aUp _ _ (right j _ _ xy) (all j))
  by_cases w : W y
  · apply Or.inl
    intro j
    have r : value A B G (R i x) := Or.inr ⟨yes,fun v => off (lo i x v)⟩
    have rs : le (R i x) (S j y) := fun k z => cross i j y k (left i x y xy k z)
    exact (total _ _ rs r).resolve_right (fun h => h.2 (hi j y w))
  · exact Or.inr ⟨⟨i,bUp _ _ (left i _ _ xy) yes⟩,w⟩

theorem resultUp (aUp : up A) (bUp : up B) (read : pos raw)
    (inner : up (middle A B W R S)) : up (result A B W R S raw) := by
  rintro x y xy (h | ⟨h,k⟩)
  · exact Or.inl (aUp _ _ (read _ _ xy) h)
  · exact Or.inr ⟨bUp _ _ (read _ _ xy) h,inner x y xy k⟩

/-- The only inputs that constrain the middle are live inputs. -/
theorem agreement (E : Word I → Word J)
    (read : ∀ x, raw (E x) = x) (guard : ∀ x, W (E x) ↔ G x) :
    (∀ x, result A B W R S raw (E x) ↔ value A B G x) ↔
    (∀ x, ¬ A x → B x →
      ((¬ G x → (∀ j, A (S j (E x))) ∨ ∃ i, B (R i (E x))) ∧
       (G x → ∃ j, ¬ A (S j (E x))))) := by
  classical
  constructor
  · intro ok x na b
    have eq := ok x
    unfold result middle at eq
    rw [read,guard] at eq
    constructor
    · intro low
      exact ((eq.mpr (Or.inr ⟨b,low⟩)).resolve_left na).2.imp_right And.left
    · intro high
      refine Classical.byContradiction fun none => ?_
      have all : ∀ j, A (S j (E x)) :=
        fun j => Classical.byContradiction (fun h => none ⟨j,h⟩)
      exact ((eq.mp (Or.inr ⟨b,Or.inl all⟩)).resolve_left na).2 high
  · intro ok x
    unfold result middle
    rw [read,guard]
    constructor
    · rintro (a | ⟨b,m⟩)
      · exact Or.inl a
      by_cases a : A x
      · exact Or.inl a
      refine Or.inr ⟨b,fun high => ?_⟩
      obtain ⟨j,no⟩ := (ok x a b).2 high
      exact m.elim (fun all => no (all j)) (fun h => h.2 high)
    · rintro (a | ⟨b,low⟩)
      · exact Or.inl a
      by_cases a : A x
      · exact Or.inl a
      exact Or.inr ⟨b, ((ok x a b).1 low).imp_right (fun h => ⟨h,low⟩)⟩

#print axioms middleUp
#print axioms resultUp
#print axioms agreement
end GuardLift
