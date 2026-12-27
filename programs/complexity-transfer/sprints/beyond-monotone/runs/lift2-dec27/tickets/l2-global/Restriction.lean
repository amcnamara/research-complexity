import Std

/-! One physical NOT. Cutting its output leaves one extra input and a
positive program which still supplies its producer. Each binary gate
makes one wire available to the entire remaining program. -/
namespace GlobalRestriction

abbrev Word (I : Type) := I → Bool
abbrev Wire (X : Type) := X → Bool
abbrev Bank (X : Type) := Wire X → Prop
variable {X Y I J : Type} {n : Nat}

def plus (B : Bank X) (w : Wire X) : Bank X := fun u => B u ∨ u = w

def gate (op : Bool) (u v : Wire X) : Wire X :=
  fun x => if op then u x && v x else u x || v x

inductive Run : Bank X → Nat → Wire X → Wire X → Prop
| done {B : Bank X} {p o : Wire X} (hp : B p) (ho : B o) : Run B 0 p o
| step {B : Bank X} {p o u v : Wire X} {t : Nat} (op : Bool)
    (hu : B u) (hv : B v) (tail : Run (plus B (gate op u v)) t p o) :
    Run B (t+1) p o

def Raises (B : Bank X) (x y : X) : Prop :=
  ∀ u, B u → u x = true → u y = true

theorem Run.rises {B : Bank X} {p o : Wire X} (r : Run B n p o)
    (x y : X) (h : Raises B x y) :
    (p x = true → p y = true) ∧ (o x = true → o y = true) := by
  induction r with
  | done hp ho => exact ⟨h _ hp, h _ ho⟩
  | @step B p o u v t op hu hv _ ih =>
    apply ih
    intro f hf
    rcases hf with h' | rfl
    · exact h _ h'
    · have a := h _ hu
      have b := h _ hv
      cases op
      · simp only [gate, Bool.false_eq_true, ↓reduceIte, Bool.or_eq_true]
        exact Or.imp a b
      · simp only [gate, ↓reduceIte, Bool.and_eq_true]
        exact And.imp a b

theorem Run.pull {B : Bank X} {p o : Wire X} (r : Run B n p o)
    (m : Y → X) (C : Bank Y) (h : ∀ u, B u → C (u ∘ m)) :
    Run C n (p ∘ m) (o ∘ m) := by
  induction r generalizing C with
  | done hp ho => exact .done (h _ hp) (h _ ho)
  | @step B p o u v t op hu hv _ ih =>
    apply Run.step op (h _ hu) (h _ hv)
    apply ih
    intro w hw
    rcases hw with h' | rfl
    · exact Or.inl (h _ h')
    · exact Or.inr rfl

def raw (I : Type) : Bank (Word I) :=
  fun u => (∃ b, u = fun _ => b) ∨ (∃ i, u = fun x => x i)

def cut (J : Type) : Bank (Word J × Bool) :=
  fun u => (∃ b, u = fun _ => b) ∨ (∃ j, u = fun x => x.1 j) ∨ u = Prod.snd

def Projection (π : Word I → Word I → Word J) : Prop :=
  ∀ j, (∃ b, ∀ x y, π x y j = b) ∨
    (∃ i, ∀ x y, π x y j = x i) ∨ (∃ i, ∀ x y, π x y j = y i)

def zero (I : Type) : Word I := fun _ => false

theorem slice {π : Word I → Word I → Word J} (hπ : Projection π)
    {p o : Wire (Word J × Bool)} (r : Run (cut J) n p o)
    (l s : Word I → Word I)
    (hl : ∀ i, raw I (fun x => l x i)) (hs : ∀ i, raw I (fun x => s x i)) (z : Bool) :
    ∃ a, Run (raw I) n a (fun x => o (π (l x) (s x), z)) := by
  refine ⟨_, r.pull (fun x => (π (l x) (s x), z)) (raw I) ?_⟩
  intro u hu
  rcases hu with ⟨b,rfl⟩ | ⟨j,rfl⟩ | rfl
  · exact Or.inl ⟨b,rfl⟩
  · change raw I (fun x => π (l x) (s x) j)
    rcases hπ j with ⟨b,h⟩ | ⟨i,h⟩ | ⟨i,h⟩
    · exact Or.inl ⟨b, funext fun _ => h _ _⟩
    · simp only [h]
      exact hl i
    · simp only [h]
      exact hs i
  · exact Or.inl ⟨z,rfl⟩

def Separates (U V : Word I → Prop) (f : Wire (Word I)) : Prop :=
  (∀ x, U x → f x = true) ∧ (∀ x, V x → f x = false)

def joined (g : Wire (Word J)) (o : Wire (Word J × Bool)) (x : Word J) :=
  o (x, !(g x))

/-- The hypotheses permit arbitrary behavior in the gap. The producer
and output share a single bank of n paid gates. -/
theorem extract {π : Word I → Word I → Word J} (hπ : Projection π)
    {g : Wire (Word J)} {o : Wire (Word J × Bool)}
    (run : Run (cut J) n (fun t => g t.1) o)
    (U V : Word I → Prop) (bottom : V (zero I))
    (yes : ∀ x y, U x ∨ U y → joined g o (π x y) = true)
    (no : ∀ x y, V x → V y → joined g o (π x y) = false) :
    ∃ a f, Run (raw I) n a f ∧ Separates U V f := by
  have ident : ∀ i, raw I (fun x => x i) := fun i => Or.inr ⟨i,rfl⟩
  have const : ∀ (w : Word I) i, raw I (fun _ => w i) :=
    fun w i => Or.inl ⟨w i,rfl⟩
  by_cases bad : ∃ b, V b ∧ g (π b (zero I)) = true
  · obtain ⟨b, hb, hg⟩ := bad
    have force : ∀ y, g (π b y) = true := by
      intro y
      apply (run.rises (π b (zero I), false) (π b y, false) ?_).1 hg
      intro u hu
      rcases hu with ⟨c,rfl⟩ | ⟨j,rfl⟩ | rfl
      · exact id
      · change π b (zero I) j = true → π b y j = true
        rcases hπ j with ⟨c,h⟩ | ⟨i,h⟩ | ⟨i,h⟩ <;> simp [h, zero]
      · exact id
    obtain ⟨a, r⟩ := slice hπ run (fun _ => b) id (const b) ident false
    refine ⟨a, _, r, ?_, ?_⟩
    · intro y hy
      simpa [joined, force] using yes b y (Or.inr hy)
    · intro y hy
      simpa [joined, force] using no b y hb hy
  · obtain ⟨a, r⟩ := slice hπ run id (fun _ => zero I) ident (const _) true
    refine ⟨a, _, r, ?_, ?_⟩
    · intro x hx
      apply (run.rises (π x (zero I), !(g (π x (zero I)))) (π x (zero I), true) ?_).2
      · exact yes x (zero I) (Or.inl hx)
      · intro u hu
        rcases hu with ⟨c,rfl⟩ | ⟨j,rfl⟩ | rfl
        · exact id
        · exact id
        · exact fun _ => rfl
    · intro x hx
      have hg : g (π x (zero I)) = false := Bool.eq_false_iff.mpr fun h => bad ⟨x,hx,h⟩
      simpa [joined, hg] using no x (zero I) hx bottom

#print axioms Run.rises
#print axioms Run.pull
#print axioms slice
#print axioms extract
end GlobalRestriction
