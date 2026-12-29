import Mathlib.Algebra.Group.Subgroup.Basic

namespace JoinedWeights

variable {X W : Type*} [AddCommGroup X] [AddCommGroup W]

/-- The named right sides are arbitrary, and may include repeated names.
    'allowed' is the subspace of old enabled coordinates including the
    old auxiliary variables. Addition is vector addition over the field.
    This lemma works for any commutative additive groups. -/
def joined (A : X →+ W) (allowed : AddSubgroup X) : List W → X → Prop
  | [], x => x = 0
  | a :: rest, x => ∃ y ∈ allowed, A y = a ∧ ∃ z, joined A allowed rest z ∧ y + z = x

variable {A : X →+ W} {U : AddSubgroup X}

theorem joinedSound {l : List W} {x : X} (h : joined A U l x) :
    x ∈ U ∧ A x = l.sum := by
  induction l generalizing x with
  | nil =>
    simp [joined] at h
    subst x
    exact ⟨U.zero_mem, by simp⟩
  | cons a l ih =>
    rw [joined] at h
    obtain ⟨y,hy,ay,z,hz,rfl⟩ := h
    obtain ⟨uz,az⟩ := ih hz
    exact ⟨U.add_mem hy uz, by rw [map_add, ay, az, List.sum_cons]⟩

theorem joinedExists (onto : ∀ a, ∃ y ∈ U, A y = a) (l : List W) :
    ∃ x, joined A U l x := by
  induction l with
  | nil => exact ⟨0, by rw [joined]⟩
  | cons a rest ih =>
    obtain ⟨y,hy,ay⟩ := onto a
    obtain ⟨x,hx⟩ := ih
    exact ⟨y+x, by rw [joined]; exact ⟨y,hy,ay,x,hx,rfl⟩⟩

/-- The first term carries all the kernel freedom. This is why the
    zero target must be kept even if its binary description is empty. -/
theorem joinedExact (onto : ∀ a, ∃ y ∈ U, A y = a) (a : W) (rest : List W) (x : X) :
    joined A U (a :: rest) x ↔ x ∈ U ∧ A x = a + rest.sum := by
  constructor
  · intro h
    simpa using joinedSound h
  · rintro ⟨hx,ax⟩
    obtain ⟨z,hz⟩ := joinedExists onto rest
    obtain ⟨uz,az⟩ := joinedSound hz
    rw [joined]
    exact ⟨x-z,U.sub_mem hx uz,by rw [map_sub,ax,az,add_sub_cancel_right],
      z,hz,sub_add_cancel _ _⟩

/-- RHS increments are written with minus signs for generality.
    In characteristic two these are the positive column contributions.
    'erase' embeds the old real prefix with old auxiliary variables set
    to zero. 'last' is the independent last equation on the new values. -/
theorem replaceAux {Y Z : Type*} (erase : Y → X) (inc : Z → W)
    (terms : Z → List W) (represented : ∀ z, (terms z).sum = -inc z)
    (last : Y → Z → Prop) (onto : ∀ a, ∃ y ∈ U, A y = a)
    (t : W) (y : Y) (z : Z) :
    (joined A U (t :: terms z) (erase y) ∧ last y z) ↔
    (erase y ∈ U ∧ A (erase y) + inc z = t ∧ last y z) := by
  rw [joinedExact onto, represented, ← sub_eq_add_neg, ← eq_sub_iff_add_eq]
  exact and_assoc

#print axioms joinedSound
#print axioms joinedExists
#print axioms joinedExact
#print axioms replaceAux

end JoinedWeights
