import Mathlib.Tactic.Choose

namespace LocalOrders

/-- Arbitrary private questions can depend on which common record was observed. -/
inductive Game (D : Type) where
  | terminal
  | row (bit : D → Bool) (next : Bool → Game D)
  | col (bit : D → Bool) (next : Bool → Game D)
  | pub (record : D → Bool × Bool) (next : Bool × Bool → Game D)

variable {D : Type}

def kept : Game D → D → D → Prop
  | .terminal, _, _ => True
  | .row bit next, x, y => kept (next (bit x)) x y
  | .col bit next, x, y => kept (next (bit y)) x y
  | .pub record next, x, y =>
    record x = record y ∧ kept (next (record x)) x y

/-- The new tree may use public records, constants, binary OR and binary AND.
The private bit functions index the source protocol only. -/
inductive Realizes : Game D → (D → Prop) → Prop where
  | const (p : Prop) : Realizes .terminal (fun _ => p)
  | disj {bit : D → Bool} {next : Bool → Game D} {f : Bool → D → Prop}
      (children : ∀ j, Realizes (next j) (f j)) :
      Realizes (.row bit next) (fun x => ∃ j, f j x)
  | conj {bit : D → Bool} {next : Bool → Game D} {f : Bool → D → Prop}
      (children : ∀ j, Realizes (next j) (f j)) :
      Realizes (.col bit next) (fun x => ∀ j, f j x)
  | select {record : D → Bool × Bool} {next : Bool × Bool → Game D}
      {f : Bool × Bool → D → Prop} (children : ∀ j, Realizes (next j) (f j)) :
      Realizes (.pub record next) (fun x => f (record x) x)

/-- The separating formula for each forbidden rectangle uses the very same
tree shape and public selectors. It never queries the private functions. -/
theorem separate (g : Game D) (A B : D → Prop)
    (bad : ∀ x y, A x → B y → ¬kept g x y) :
    ∃ f, Realizes g f ∧ (∀ x, A x → f x) ∧ (∀ y, B y → ¬f y) := by
  induction g generalizing A B with
  | terminal =>
    refine ⟨_, Realizes.const (∃ x, A x), fun x hx => ⟨x, hx⟩, ?_⟩
    rintro y hy ⟨x, hx⟩
    exact bad x y hx hy (by simp [kept])
  | row bit next ih =>
    have sub (j : Bool) := ih j (fun x => A x ∧ bit x = j) B (by
      rintro x y ⟨hx, he⟩ hy h
      apply bad x y hx hy
      simpa only [kept, he] using h)
    choose f hr ha hb using sub
    exact ⟨_, .disj hr, fun x hx => ⟨bit x, ha _ x ⟨hx, rfl⟩⟩,
      fun y hy h => h.elim (fun j hj => hb j y hy hj)⟩
  | col bit next ih =>
    have sub (j : Bool) := ih j A (fun y => B y ∧ bit y = j) (by
      rintro x y hx ⟨hy, he⟩ h
      apply bad x y hx hy
      simpa only [kept, he] using h)
    choose f hr ha hb using sub
    exact ⟨_, .conj hr, fun x hx j => ha j x hx,
      fun y hy h => hb (bit y) y ⟨hy, rfl⟩ (h (bit y))⟩
  | pub record next ih =>
    have sub (j : Bool × Bool) := ih j
      (fun x => A x ∧ record x = j) (fun y => B y ∧ record y = j) (by
        rintro x y ⟨hx, he⟩ ⟨hy, hf⟩ h
        apply bad x y hx hy
        simpa only [kept, he, hf, true_and, eq_self_iff_true] using h)
    choose f hr ha hb using sub
    exact ⟨_, .select hr, fun x hx => ha (record x) x ⟨hx, rfl⟩,
      fun y hy => hb (record y) y ⟨hy, rfl⟩⟩

#print axioms separate

/-- If two total parities disagree and the first halves agree,
binary search can move to the second halves. -/
theorem halve (a b c d : Bool) (different : xor a b ≠ xor c d)
    (same : a = c) : b ≠ d := by
  intro h
  exact different (by rw [same, h])

#print axioms halve

end LocalOrders
