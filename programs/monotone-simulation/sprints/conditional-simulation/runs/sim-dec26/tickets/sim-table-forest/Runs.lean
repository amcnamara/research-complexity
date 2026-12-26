import Mathlib.Data.Finset.Card

namespace ForestTest

/-- A restricted two-rail computation. The leaf semantics can already
    incorporate a projection to orientation bits or their complements. -/
inductive Expr (Ω : Type) where
  | lit : (Ω → Prop) → Expr Ω
  | gate : Bool → Expr Ω → Expr Ω → Expr Ω

variable {Ω : Type}

def evalAt : Expr Ω → Ω → Prop
  | .lit f, x => f x
  | .gate true a b, x => evalAt a x ∧ evalAt b x
  | .gate false a b, x => evalAt a x ∨ evalAt b x

def toll (prev : Option Bool) (op : Bool) : ℕ :=
  if prev = some op then 0 else 1

/-- A proof may end at a subcomputation true on the entire cube.
    A change of operation starts a new run, including at the root. -/
inductive Cert (x : Ω) : Expr Ω → Option Bool → ℕ → Prop where
  | stable {a p n} : (∀ z, evalAt a z) → Cert x a p n
  | lit {f p n} : f x → Cert x (.lit f) p n
  | both {a b p n} : toll p true ≤ n →
      Cert x a (some true) (n - toll p true) →
      Cert x b (some true) (n - toll p true) →
      Cert x (.gate true a b) p n
  | left {a b p n} : toll p false ≤ n →
      Cert x a (some false) (n - toll p false) →
      Cert x (.gate false a b) p n
  | right {a b p n} : toll p false ≤ n →
      Cert x b (some false) (n - toll p false) →
      Cert x (.gate false a b) p n

def cut : Expr Ω → Option Bool → ℕ → Ω → Prop
  | .lit f, _, _, x => f x
  | .gate op a b, p, n, x =>
      (∀ z, evalAt (.gate op a b) z) ∨
        (toll p op ≤ n ∧
          if op then (cut a (some op) (n - toll p op) x ∧
                      cut b (some op) (n - toll p op) x)
          else (cut a (some op) (n - toll p op) x ∨
                cut b (some op) (n - toll p op) x))

theorem sound {a : Expr Ω} {p n x} (h : cut a p n x) : evalAt a x := by
  induction a generalizing p n with
  | lit f => exact h
  | gate op a b ia ib =>
      rw [cut] at h
      rcases h with h | ⟨_, h⟩
      · exact h x
      cases op
      · simp only [Bool.false_eq_true, if_false] at h
        exact Or.imp ia ib h
      · simp only [if_true] at h
        exact ⟨ia h.1, ib h.2⟩

theorem survives {a : Expr Ω} {p n x} (h : Cert x a p n) : cut a p n x := by
  induction h with
  | @stable a p n h =>
      cases a with
      | lit f => exact h x
      | gate op u v => exact Or.inl h
  | lit h => exact h
  | both ht _ _ ia ib => exact Or.inr ⟨ht, ia, ib⟩
  | left ht _ ia => exact Or.inr ⟨ht, Or.inl ia⟩
  | right ht _ ib => exact Or.inr ⟨ht, Or.inr ib⟩

theorem pivotal {a : Expr Ω} {p n x y} (h : Cert x a p n) (reject : ¬ evalAt a y) :
    cut a p n x ∧ ¬ cut a p n y :=
  ⟨survives h, fun h' => reject (sound h')⟩

#print axioms sound
#print axioms survives
#print axioms pivotal
end ForestTest
