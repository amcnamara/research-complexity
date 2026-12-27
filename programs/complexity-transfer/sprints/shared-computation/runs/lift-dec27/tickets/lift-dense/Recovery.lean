import Mathlib.Data.Fintype.Card

/-! Injectivity of the records in probability.md. A first pairing may
certify the order of dependencies. This order need not be part of
the record or consistent with the second pairing's deletion order. -/
namespace DenseRecovery

variable {S : Type*} (turn : S → Bool → S)

/-- Traverse the specified pairs, then choose one outgoing stub. -/
def endStub (mate : S → S) (last : Bool) (x : S) : List Bool → S
  | [] => turn x last
  | b :: tail => endStub mate last (mate (turn x b)) tail

/-- Stubs whose partners are queried, in order. The final choice
does not require a lookup. -/
def reads (mate : S → S) (x : S) : List Bool → List S
  | [] => []
  | b :: tail => turn x b :: reads mate (mate (turn x b)) tail

theorem path {f g : S → S} {last : Bool} {x : S} {bits : List Bool}
    (agree : ∀ y ∈ reads turn f x bits, f y = g y) :
    endStub turn f last x bits = endStub turn g last x bits := by
  induction bits generalizing x with
  | nil => rfl
  | cons b tail ih =>
    rw [reads] at agree
    rw [endStub, endStub, ← agree (turn x b) (by simp)]
    exact ih fun y hy => agree y (List.mem_cons_of_mem _ hy)

/-- A record consists of the retained pairs, the starts, and the
two parts of the word on each start. The ranking is an auxiliary
witness only for f. Rank zero can be used on retained stubs. -/
theorem unique (f g : S → S) (inv : Function.Involutive f) (other : Function.Involutive g)
    (kept start : S → Prop) (bits : S → List Bool) (last : S → Bool)
    (retained : ∀ x, kept x → f x = g x)
    (cover : ∀ x, kept x ∨ start x ∨ start (f x))
    (one : ∀ x, start x → f x = endStub turn f (last x) x (bits x))
    (two : ∀ x, start x → g x = endStub turn g (last x) x (bits x))
    (order : S → ℕ) (same : ∀ x, order (f x) = order x)
    (before : ∀ x, start x → ∀ y ∈ reads turn f x (bits x), order y < order x) :
    f = g := by
  have atOrder (n : ℕ) : ∀ x, order x = n → f x = g x := by
    induction n using Nat.strong_induction_on with
    | h n ih =>
      have fromStart (x : S) (hs : start x) (hx : order x = n) : f x = g x := by
        rw [one x hs, two x hs]
        apply path
        intro y hy
        exact ih (order y) ((before x hs y hy).trans_eq hx) y rfl
      intro x hx
      rcases cover x with keep | left | right
      · exact retained x keep
      · exact fromStart x left hx
      · have h := fromStart (f x) right ((same x).trans hx)
        calc
          f x = g (g (f x)) := (other _).symm
          _ = g (f (f x)) := congrArg g h.symm
          _ = g x := congrArg g (inv x)
  exact funext fun x => atOrder (order x) x rfl

/-- For the counting step the first matching supplies its own
witness. C includes the retained matching. -/
theorem count {F C : Type*} [Fintype F] [Fintype C]
    (mate : F → S → S) (inj : Function.Injective mate)
    (inv : ∀ f, Function.Involutive (mate f))
    (code : F → C) (kept start : C → S → Prop)
    (bits : C → S → List Bool) (last : C → S → Bool)
    (partner : C → S → S)
    (retained : ∀ f x, kept (code f) x → mate f x = partner (code f) x)
    (cover : ∀ f x, kept (code f) x ∨ start (code f) x ∨ start (code f) (mate f x))
    (valid : ∀ f x, start (code f) x →
      mate f x = endStub turn (mate f) (last (code f) x) x (bits (code f) x))
    (order : F → S → ℕ) (same : ∀ f x, order f (mate f x) = order f x)
    (before : ∀ f x, start (code f) x →
      ∀ y ∈ reads turn (mate f) x (bits (code f) x), order f y < order f x) :
    Fintype.card F ≤ Fintype.card C := by
  apply Fintype.card_le_of_injective code
  intro f g eq
  apply inj
  refine unique turn (mate f) (mate g) (inv f) (inv g) (kept (code f)) (start (code f))
    (bits (code f)) (last (code f)) ?_ (cover f) (valid f) ?_ (order f) (same f) (before f)
  · intro x hx
    rw [retained f x hx, eq]
    exact (retained g x (eq ▸ hx)).symm
  · rw [eq]
    exact valid g

#print axioms path
#print axioms unique
#print axioms count

end DenseRecovery
