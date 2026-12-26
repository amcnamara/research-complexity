import Std

namespace Region.Choices
variable {I X A : Type}

def raw (r : I → X → Prop) (s : I → Prop) (x : X) :=
  ∀ i, s i → r i x

def covers (r p : I → X → Prop) (s : I → Prop) (x : X) :=
  raw r s x ∧ ∀ i, (¬∀ y, raw r s y → r i y) → p i x

/-- X is the whole stipulated weight slice. The set s need not be
    induced by the regional failures of any accepting input. -/
theorem listed (r p : I → X → Prop) (s : I → Prop) (x : X)
    [DecidablePred s] (ok : ∀ i, if s i then r i x else p i x) : covers r p s x := by
  constructor
  · intro i hi
    simpa [hi] using ok i
  · intro i notForced
    have hi : ¬s i := fun a => notForced (fun _ pass => pass i a)
    simpa [hi] using ok i

theorem valid (r p : I → X → Prop) (s : I → Prop) (x : X)
    (cert : covers r p s x) : ∀ i, r i x ∨ p i x := by
  intro i
  by_cases h : ∀ y, raw r s y → r i y
  · exact Or.inl (h _ cert.1)
  · exact Or.inr (cert.2 _ h)

/-- Among a finite list of possible choices, if a random choice fails
    on exactly k of n labels, a list of m independent choices misses
    in k^m cases. Repeated labels implement integer weights. -/
def misses (x : X) (passes : A → X → Bool) (options : List A) : Nat → Nat
  | 0 => 1
  | m+1 => (options.filter (fun a => !(passes a x))).length * misses x passes options m

theorem power (x : X) (passes : A → X → Bool) (options : List A)
    (k : Nat) (count : (options.filter (fun a => !(passes a x))).length = k) (m : Nat) :
    misses x passes options m = k^m := by
  induction m with
  | zero => simp [misses]
  | succ m ih => simp [misses,count,ih,Nat.pow_succ,Nat.mul_comm]

#print axioms listed
#print axioms valid
#print axioms power
end Region.Choices
