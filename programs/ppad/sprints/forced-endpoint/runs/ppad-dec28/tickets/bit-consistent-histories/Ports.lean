import Std

/- Work under one fixed choice function. The gate queries at a name v
   are represented by an arbitrary predicate Q v. -/
namespace ExactPorts

variable {V : Type} [DecidableEq V] (o : V) (S P : V → V)

def legal (a : Bool × V) : Prop := a.1 = true ∨ a.2 ≠ o

def mate : Bool × V → Option (Bool × V)
  | (true,  x) =>
      if P (S x) = x then some (false, S x)
      else if S (P x) = x then none else some (false, x)
  | (false, x) =>
      if S (P x) = x then some (true, P x)
      else if P (S x) = x then none else some (true, x)

def uses : Bool × V → V → Prop
  | (true, x),  v => v = x ∨ v = S x ∨ (P (S x) ≠ x ∧ v = P x)
  | (false, x), v => v = x ∨ v = P x ∨ (S (P x) ≠ x ∧ v = S x)

theorem matched (p0 : P o = o) (f0 : P (S o) = o) (s0 : S o ≠ o)
    (a b : Bool × V) (ha : legal o a) (h : mate S P a = some b) :
    legal o b ∧ b.1 = !a.1 ∧ mate S P b = some a ∧
    ∀ v, uses S P a v ↔ uses S P b v := by
  rcases a with ⟨a, x⟩
  cases a
  · simp only [legal, Bool.false_eq_true, false_or] at ha
    by_cases back : S (P x) = x
    · simp only [mate, back, if_true, Option.some.injEq] at h
      subst b
      refine ⟨Or.inl rfl, rfl, ?_, ?_⟩
      · simp [mate, back]
      · intro v
        simp only [uses, back]
        simp [or_comm]
    · by_cases fwd : P (S x) = x
      · simp [mate, back, fwd] at h
      · simp [mate, back, fwd] at h
        subst b
        refine ⟨Or.inl rfl, rfl, ?_, ?_⟩
        · simp [mate, back, fwd]
        · intro v
          simp [uses, back, fwd, or_comm]
  · by_cases fwd : P (S x) = x
    · simp only [mate, fwd, if_true, Option.some.injEq] at h
      subst b
      have nz : S x ≠ o := by
        intro bad
        have e : o = x := by rw [bad, p0] at fwd; exact fwd
        exact s0 (e.symm ▸ bad)
      refine ⟨Or.inr nz, rfl, ?_, ?_⟩
      · simp [mate, fwd]
      · intro v
        simp only [uses, fwd]
        simp [or_comm]
    · by_cases back : S (P x) = x
      · simp [mate, fwd, back] at h
      · simp [mate, fwd, back] at h
        subst b
        have nz : x ≠ o := by intro bad; subst x; exact fwd f0
        refine ⟨Or.inr nz, rfl, ?_, ?_⟩
        · simp [mate, back, fwd]
        · intro v
          simp [uses, back, fwd, or_comm]

theorem keys {K : Type} (Q : V → K → Prop)
    (p0 : P o = o) (f0 : P (S o) = o) (s0 : S o ≠ o)
    (a b : Bool × V) (ha : legal o a) (h : mate S P a = some b) (k : K) :
    (∃ v, uses S P a v ∧ Q v k) ↔ (∃ v, uses S P b v ∧ Q v k) := by
  have e := (matched o S P p0 f0 s0 a b ha h).2.2.2
  simp only [e]

def exactAt (x : V) : Prop :=
  x ≠ o ∧ ¬ (P (S x) = x ↔ S (P x) = x)

theorem answer (f0 : P (S o) = o) (x : V) :
    exactAt o S P x ↔
    ∃ sign, (legal o (sign, x) ∧ mate S P (sign, x) = none) ∧
      (∀ other, legal o (other, x) → mate S P (other, x) = none → other = sign) ∧
      (∀ v, uses S P (sign, x) v ↔ (v = x ∨ v = S x ∨ v = P x)) := by
  by_cases hx : x = o
  · subst x
    simp [exactAt, Bool.exists_bool, legal, mate, f0]
  by_cases fwd : P (S x) = x <;> by_cases back : S (P x) = x <;>
    simp [exactAt, Bool.exists_bool, Bool.forall_bool, legal, mate, uses, hx, fwd, back, or_comm]

#print axioms matched
#print axioms keys
#print axioms answer

end ExactPorts
