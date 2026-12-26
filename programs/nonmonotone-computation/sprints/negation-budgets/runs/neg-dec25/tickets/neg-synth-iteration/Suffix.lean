import Std

/- Raw bits are indexed by α, formal NOT outputs by Nat.
   Only slots below h are used. L labels proofs, not leaves. -/
namespace Suffix

variable {α L : Type}
abbrev Word (ι : Type) := ι → Prop

def Below {ι : Type} (s x : Word ι) : Prop := ∀ i, s i → x i

def Until (j : Nat) (s x : Word Nat) : Prop := ∀ i, i < j → s i → x i

def Same (j : Nat) (s x : Word Nat) : Prop := ∀ i, i < j → (s i ↔ x i)

structure Circuit (α : Type) where
  h : Nat
  g : Nat → Word α → Word Nat → Prop
  H : Word α → Word Nat → Prop
  u : Word α → Word Nat
  record : ∀ x i, i < h → (u x i ↔ ¬ g i x (u x))
  guard : ∀ i, i < h → ∀ s x t z, Below s x → Until i t z → g i s t → g i x z
  output : ∀ s x t z, Below s x → Until h t z → H s t → H x z

variable (C : Circuit α)
def f (x : Word α) := C.H x (C.u x)
def Q (x : Word α) (z : Word Nat) := C.H x z ∧ ∀ i, i < C.h → z i ∨ C.g i x z

/-- An enabled proof of the product forces agreement of the
    actual histories up to the last slot still being checked. -/
theorem recover {k : Nat} {s x : Word α} {t : Word Nat}
    (kmax : k ≤ C.h) (raw : Below s x) (partialBits : Until k t (C.u x))
    (proof : Q C s t) : Same k (C.u s) (C.u x) := by
  intro i
  induction i using Nat.strongRecOn with
  | ind i ih =>
    intro small
    have limit := Nat.lt_of_lt_of_le small kmax
    have before : Until i (C.u s) (C.u x) :=
      fun j hj => (ih j hj (Nat.lt_trans hj small)).mp
    have used : Until i t (C.u s) := by
      intro j hj bit
      exact (ih j hj (Nat.lt_trans hj small)).mpr
        (partialBits j (Nat.lt_trans hj small) bit)
    constructor
    · intro bit
      rcases proof.2 i limit with flag | high
      · exact partialBits i small flag
      · exact False.elim ((C.record s i limit).mp bit
          (C.guard i limit s s t (C.u s) (fun _ h => h) used high))
    · intro bit
      exact (C.record s i limit).mpr fun high =>
        (C.record x i limit).mp bit (C.guard i limit s x _ _ raw before high)

/-- The usual proof semantics of a positive DAG. Existence of a proof
    whose leaves are high is exactly truth of the producer. -/
def Presents (s : L → Word α) (t : L → Word Nat) : Prop :=
  ∀ x z, Q C x z ↔ ∃ l, Below (s l) x ∧ Until C.h (t l) z

/-- The language {l | f(s l)} does not depend on k. Activating all
    flags from k onwards amounts to only checking Until k. -/
theorem compile (s : L → Word α) (t : L → Word Nat) (correct : Presents C s t)
    {k : Nat} (kmax : k ≤ C.h)
    (ordered : ∀ a b, Below a b → Same k (C.u a) (C.u b) → f C a → f C b)
    (x : Word α) :
    f C x ↔ ∃ l, Below (s l) x ∧ Until k (t l) (C.u x) ∧ f C (s l) := by
  have own (l : L) : Q C (s l) (t l) :=
    (correct _ _).mpr ⟨l, fun _ h => h, fun _ _ h => h⟩
  constructor
  · intro yes
    have full : Q C x (C.u x) := by
      refine ⟨yes, ?_⟩
      intro i hi
      rw [C.record x i hi]
      exact (Classical.em _).symm
    obtain ⟨l, raw, bits⟩ := (correct _ _).mp full
    have agree := recover C (Nat.le_refl _) raw bits (own l)
    have lift : Until C.h (t l) (C.u (s l)) :=
      fun i hi b => (agree i hi).mpr (bits i hi b)
    exact ⟨l, raw, fun i hi => bits i (Nat.lt_of_lt_of_le hi kmax),
      C.output _ _ _ _ (fun _ h => h) lift (own l).1⟩
  · rintro ⟨l, raw, bits, yes⟩
    exact ordered _ _ raw (recover C kmax raw bits (own l)) yes

#print axioms recover
#print axioms compile
end Suffix
