import Std

namespace Region.Outside

variable {I A : Type}

structure Clause (I A : Type) where
  inside : A → Prop
  pos : I → Prop
  neg : I → Prop

def output (c : Clause I A) (a : A) (x : I → Prop) :=
  c.inside a ∨ (∃ i, c.pos i ∧ x i) ∨ ∃ i, c.neg i ∧ ¬ x i

/-- Extending the exterior only at positions without negative
    occurrences cannot destroy the clause, for any inside assignment. -/
theorem lift (c : Clause I A) (a : A) (x y : I → Prop)
    (sub : ∀ i, x i → y i)
    (covered : ∀ i, c.neg i → y i → x i)
    (h : output c a x) : output c a y := by
  rcases h with loc | ⟨i,hi,one⟩ | ⟨i,hi,zero⟩
  · exact Or.inl loc
  · exact Or.inr (Or.inl ⟨i,hi,sub i one⟩)
  · exact Or.inr (Or.inr ⟨i,hi,fun h => zero (covered i hi h)⟩)

/-- The path certificate is only for the actual inside word.
    Its sparse exterior may be used to test other inside words. -/
theorem certificate (clauses : A → (I → Prop) → Prop)
    (base added query negatives : I → Prop) (a : A)
    (path : ∀ y, (∀ i, query i → (y i ↔ base i ∨ added i)) →
                 (∀ i, ¬ added i → (y i ↔ base i)) → clauses a y)
    (mon : ∀ b x y, (∀ i, x i → y i) →
       (∀ i, negatives i → y i → x i) → clauses b x → clauses b y) :
    let guess := fun i => base i ∨ (added i ∧ (query i ∨ negatives i))
    clauses a guess ∧
    ∀ b, clauses b guess → clauses b (fun i => base i ∨ added i) := by
  intro guess
  constructor
  · apply path
    · intro i q
      simp [guess,q]
    · intro i off
      simp [guess,off]
  · intro b h
    refine mon b guess _ ?_ ?_ h
    · intro i hi
      exact hi.imp_right (fun h => h.1)
    · intro i neg hi
      exact hi.imp_right (fun h => ⟨h,Or.inr neg⟩)

/-- Charging every outside query to its unique target group. -/
def total (f : I → Nat) : List I → Nat
  | [] => 0
  | i :: is => f i + total f is

theorem discard (xs : List I) (pv hits : I → Nat) (cap limit : Nat)
    (small : ∀ i ∈ xs, pv i ≤ cap)
    (many : ∀ i ∈ xs, limit ≤ hits i) :
    limit * total pv xs ≤ cap * total hits xs := by
  induction xs with
  | nil => simp [total]
  | cons x xs ih =>
    obtain ⟨a,b⟩ := List.forall_mem_cons.mp small
    obtain ⟨r,s⟩ := List.forall_mem_cons.mp many
    simp only [total, Nat.mul_add]
    have h := Nat.mul_le_mul r a
    rw [Nat.mul_comm _ cap] at h
    exact Nat.add_le_add h (ih b s)

#print axioms lift
#print axioms certificate
#print axioms discard
end Region.Outside
