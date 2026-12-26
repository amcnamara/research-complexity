import Std

/-! The pivot expression as a positive separator for arbitrary reply bits.
    I is the set of deletion coordinates, C is the family of forced masks.
    The empty deletion and insertion replies are b0 and a0. -/

namespace GuardPivot

abbrev Word (K : Type) := K → Prop
variable {K : Type}

def sub (x y : Word K) := ∀ i, x i → y i
def erase (x : Word K) (i : K) : Word K := fun j => x j ∧ j ≠ i
def add (x u : Word K) : Word K := fun j => x j ∨ u j

variable (G : Word K → Prop) (I : Word K) (C : Word K → Prop)

def critical (x : Word K) : Word K := fun i => I i ∧ ¬G (erase x i)
def missing (b : Word K) : Word K := fun i => I i ∧ ¬b i

def test (a0 b0 : Prop) (a : Word K → Prop) (b : Word K) :=
  b0 ∧ (a0 ∨ ¬ G (missing I b)) ∧ ∀ d, C d → a d

variable (inc : ∀ x y, sub x y → G x → G y)

include inc in
theorem accept (x : Word K)
    (a0 b0 : Prop) (a : Word K → Prop) (b : Word K)
    (high : ∀ d, C d → G d)
    (ins0 : G x → a0)
    (ins : ∀ d, C d → G (add x d) → a d)
    (del0 : b0)
    (del : ∀ i, I i → ¬x i → b i) :
    test G I C a0 b0 a b := by
  classical
  have lx : sub (missing I b) x := by
    intro i hi
    apply Classical.byContradiction
    intro hx
    exact hi.2 (del i hi.1 hx)
  refine ⟨del0, ?_, fun d hd => ins d hd ?_⟩
  · by_cases e : G (missing I b)
    · exact Or.inl (ins0 (inc _ _ lx e))
    · exact Or.inr e
  · exact inc d _ (fun _ h => Or.inr h) (high d hd)

include inc in
theorem reject (x : Word K)
    (a0 b0 : Prop) (a : Word K → Prop) (b : Word K)
    (cover : G x → (∃ d, C d ∧ sub d x) ∨ G (critical G I x))
    (ins0 : ¬a0)
    (ins : ∀ d, C d → sub d x → ¬a d)
    (del0 : ¬G x → ¬b0)
    (del : ∀ i, I i → ¬G (erase x i) → ¬b i) :
    ¬test G I C a0 b0 a b := by
  classical
  rintro ⟨yes, mid, all⟩
  have gx : G x := by
    apply Classical.byContradiction
    intro hx
    exact del0 hx yes
  rcases cover gx with ⟨d, hd, dx⟩ | piv
  · exact ins d hd dx (all d hd)
  · have cm : sub (critical G I x) (missing I b) := by
      intro i hi
      exact ⟨hi.1, del i hi.1 hi.2⟩
    exact (mid.resolve_left ins0) (inc _ _ cm piv)

#print axioms accept
#print axioms reject
end GuardPivot
