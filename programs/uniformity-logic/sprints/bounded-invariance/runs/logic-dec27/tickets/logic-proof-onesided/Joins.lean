import Std

/- Free joining is explicit. A local path is represented by the set of
   assignment messages that it accepts. Two paths refute iff they intersect. -/
namespace OneSided

variable {X Y S I : Type}
abbrev Side (X S I : Type) := X → S → (I → Prop) → Prop

def apart (a b : I → Prop) : Prop := ∀ i, a i → ¬b i

def avoids (L : Side X S I) (R : Side Y S I) (x : X) (y : Y) : Prop :=
  ∃ s a b, L x s a ∧ R y s b ∧ apart a b

def left (L : Side X S I) (s : S) (t : I → Prop) (x : X) : Prop :=
  ∃ a, L x s a ∧ ∀ i, a i → t i

def right (R : Side Y S I) (s : S) (t : I → Prop) (y : Y) : Prop :=
  ∃ b, R y s b ∧ ∀ i, b i → ¬t i

-- The projections are independent after fixing a record and a subset.
theorem negativeCover (L : Side X S I) (R : Side Y S I) (x : X) (y : Y) :
    avoids L R x y ↔ ∃ s t, left L s t x ∧ right R s t y := by
  constructor
  · rintro ⟨s,a,b,p,q,h⟩
    exact ⟨s,a,⟨a,p,fun _ v => v⟩,⟨b,q,fun i v u => h i u v⟩⟩
  · rintro ⟨s,t,⟨a,p,l⟩,⟨b,q,r⟩⟩
    exact ⟨s,a,b,p,q,fun i u v => r i v (l i u)⟩

-- For a negative rectangle cover indexed within s by j, code j by
-- an incomparable set. Total default paths are omitted from this lemma.
variable {J : Type}

def encodeL (A : S → J → X → Prop) (word : J → I → Prop) : Side X S I :=
  fun x s a => ∃ j, A s j x ∧ a = word j

def encodeR (B : S → J → Y → Prop) (word : J → I → Prop) : Side Y S I :=
  fun y s b => ∃ j, B s j y ∧ b = fun i => ¬word j i

theorem fromRectangles (A : S → J → X → Prop) (B : S → J → Y → Prop)
    (word : J → I → Prop)
    (antichain : ∀ j k, (∀ i, word j i → word k i) → j = k) (x : X) (y : Y) :
    avoids (encodeL A word) (encodeR B word) x y ↔
      ∃ s j, A s j x ∧ B s j y := by
  constructor
  · rintro ⟨s,_,_,⟨j,l,rfl⟩,⟨k,r,rfl⟩,h⟩
    have eq := antichain j k (fun i p => Classical.byContradiction (h i p))
    subst k
    exact ⟨s,j,l,r⟩
  · rintro ⟨s,j,l,r⟩
    exact ⟨s,word j,fun i => ¬word j i,⟨j,l,rfl⟩,⟨j,r,rfl⟩,fun _ u v => v u⟩

-- A general relation can be represented by guessing the right word.
-- Here every locality test can refer to an arbitrary truth predicate.
def guessed (P : X → (I → Bool) → Prop) : Side X Unit (I × Bool) :=
  fun x _ a => ∃ y, ¬P x y ∧ a = fun p => y p.1 = p.2

def actual : Side (I → Bool) Unit (I × Bool) :=
  fun y _ b => b = fun p => y p.1 ≠ p.2

theorem arbitrary (P : X → (I → Bool) → Prop) (x : X) (y : I → Bool) :
    avoids (guessed P) actual x y ↔ ¬P x y := by
  constructor
  · rintro ⟨_,_,_,⟨z,hz,rfl⟩,h,d⟩
    unfold actual at h
    subst_vars
    have same : y = z := by
      funext i
      exact Classical.byContradiction (d (i,z i) rfl)
    exact same.symm ▸ hz
  · exact fun h => ⟨(),_,_,⟨y,h,rfl⟩,rfl,fun _ u v => v u⟩

#print axioms negativeCover
#print axioms fromRectangles
#print axioms arbitrary
end OneSided
