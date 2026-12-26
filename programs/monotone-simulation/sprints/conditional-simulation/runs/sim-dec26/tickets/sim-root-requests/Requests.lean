import Std

/- Pointwise parts of requests.md. Unfolding here proves a semantic
   property. The charged construction keeps every shared gate shared. -/
namespace Requests

inductive Expr (I : Type) where
  | lit (i : I)
  | denied (i : I)
  | fixed (v : Prop)
  | both (left right : Expr I)
  | either (left right : Expr I)

variable {I : Type}

def read (x n : I → Prop) : Expr I → Prop
  | .lit i => x i
  | .denied i => n i
  | .fixed v => v
  | .both a b => read x n a ∧ read x n b
  | .either a b => read x n a ∨ read x n b

theorem monoNeg (x n m : I → Prop) (incl : ∀ i, n i → m i) (g : Expr I) :
    read x n g → read x m g := by
  induction g with
  | denied i => exact incl i
  | lit i => exact id
  | fixed v => exact id
  | both _ _ l r => exact fun h => ⟨l h.1, r h.2⟩
  | either _ _ l r => exact fun h => h.imp l r

/-- Keep exact negatives off V, no negatives on V. -/
def restricted (V z : I → Prop) : I → Prop := fun i => ¬V i ∧ ¬z i

theorem pool (V z : I → Prop) (g : Expr I) :
    read z (restricted V z) g ↔
      ∃ T, (∀ i, T i → ¬z i) ∧ (∀ i, T i → ¬V i) ∧ read z T g := by
  constructor
  · exact fun h => ⟨restricted V z, fun _ e => e.2, fun _ e => e.1, h⟩
  · rintro ⟨T, hz, hv, h⟩
    exact monoNeg _ _ _ (fun i a => ⟨hv i a, hz i a⟩) g h

theorem upper (V z w : I → Prop) (g : Expr I)
    (agree : ∀ i, ¬V i → (z i ↔ w i)) :
    read w (restricted V z) g → read w (fun i => ¬w i) g := by
  apply monoNeg
  intro i h hw
  exact h.2 ((agree i h.1).mpr hw)

/-- A first lost positive has a local loss between the combined children
    and their trimmed parent. The gate labels 'c' give trimmed values at
    one sample. They may depend on a disclosure. -/
def loss (c : Expr I → Prop) : Expr I → Prop
  | .both a b => (c a ∧ c b ∧ ¬c (.both a b)) ∨ loss c a ∨ loss c b
  | .either a b => ((c a ∨ c b) ∧ ¬c (.either a b)) ∨ loss c a ∨ loss c b
  | _ => False

theorem firstLoss (x n : I → Prop) (c : Expr I → Prop)
    (p : ∀ i, x i → c (.lit i)) (d : ∀ i, n i → c (.denied i))
    (k : ∀ v, v → c (.fixed v)) (g : Expr I)
    (actual : read x n g) (lost : ¬c g) : loss c g := by
  induction g with
  | lit i => exact (lost (p _ actual)).elim
  | denied i => exact (lost (d _ actual)).elim
  | fixed v => exact (lost (k _ actual)).elim
  | both a b ha hb =>
    by_cases l : c a
    · by_cases r : c b
      · exact .inl ⟨l, r, lost⟩
      · exact .inr (.inr (hb actual.2 r))
    · exact .inr (.inl (ha actual.1 l))
  | either a b ha hb =>
    by_cases good : c a ∨ c b
    · exact .inl ⟨good, lost⟩
    · exact .inr (Or.imp (fun h => ha h (fun t => good (.inl t)))
        (fun h => hb h (fun t => good (.inr t))) actual)

#print axioms monoNeg
#print axioms pool
#print axioms upper
#print axioms firstLoss
end Requests
