import Std

/- Exact Boolean straight-line programs. Wires denote functions on the whole
   input domain. Each instruction retains every earlier wire for free fan-out.
   The first cost counts all gates, the second counts NOT gates. -/
namespace NativeCheck

abbrev Wire (X : Type) := X → Bool
abbrev Pool (X : Type) := Wire X → Prop

variable {X Y : Type}

def keep (S : Pool X) (w : Wire X) : Pool X := fun a => S a ∨ a = w

def two (isAnd : Bool) (a b : Wire X) : Wire X :=
  if isAnd then fun x => a x && b x else fun x => a x || b x

def flip (a : Wire X) : Wire X := fun x => !a x

inductive Builds : Pool X → Nat → Nat → Wire X → Prop
  | read {S f} (h : S f) : Builds S 0 0 f
  | bin {S a b s q f} (op : Bool) (ha : S a) (hb : S b)
      (tail : Builds (keep S (two op a b)) s q f) : Builds S (s+1) q f
  | inv {S a s q f} (ha : S a)
      (tail : Builds (keep S (flip a)) s q f) : Builds S (s+1) (q+1) f

/-- A rescheduled wire may differ on inputs outside good. -/
def Covers (p : Y → X) (good : Y → Prop) (S : Pool X) (T : Pool Y) : Prop :=
  ∀ a, S a → ∃ b, T b ∧ ∀ y, good y → b y = a (p y)

theorem Covers.extend {p : Y → X} {good : Y → Prop} {S : Pool X} {T : Pool Y}
    (h : Covers p good S T) {a : Wire X} {b : Wire Y}
    (he : ∀ y, good y → b y = a (p y)) :
    Covers p good (keep S a) (keep T b) := by
  rintro w (hw | rfl)
  · obtain ⟨u, hu, eq⟩ := h w hw
    exact ⟨u, Or.inl hu, eq⟩
  · exact ⟨b, Or.inr rfl, he⟩

/-- Rewire every consumer, including any later negations, at unchanged cost. -/
theorem simulate {p : Y → X} {good : Y → Prop} {S : Pool X} {T : Pool Y}
    {s q : Nat} {f : Wire X} (h : Builds S s q f) (hw : Covers p good S T) :
    ∃ g, Builds T s q g ∧ ∀ y, good y → g y = f (p y) := by
  induction h generalizing T with
  | read hf =>
    obtain ⟨g, hg, e⟩ := hw _ hf
    exact ⟨g, .read hg, e⟩
  | @bin S a b s q f op ha hb tail ih =>
    obtain ⟨u, hu, eu⟩ := hw _ ha
    obtain ⟨v, hv, ev⟩ := hw _ hb
    have same : ∀ y, good y → two op u v y = two op a b (p y) := by
      intro y hy
      cases op <;> simp only [two, Bool.false_eq_true, ↓reduceIte, eu y hy, ev y hy]
    obtain ⟨g, hg, e⟩ := ih (hw.extend same)
    exact ⟨g, .bin op hu hv hg, e⟩
  | @inv S a s q f ha tail ih =>
    obtain ⟨u, hu, eu⟩ := hw _ ha
    have same : ∀ y, good y → flip u y = flip a (p y) := by
      intro y hy
      simp only [flip, eu y hy]
    obtain ⟨g, hg, e⟩ := ih (hw.extend same)
    exact ⟨g, .inv hu hg, e⟩

theorem appendOr {S : Pool X} {s q : Nat} {f u : Wire X}
    (h : Builds S s q f) (hu : S u) :
    Builds S (s+1) q (two false u f) := by
  induction h with
  | read hf => exact .bin false hu hf (.read (Or.inr rfl))
  | bin op ha hb _ ih => exact .bin op ha hb (ih (Or.inl hu))
  | inv ha _ ih => exact .inv ha (ih (Or.inl hu))

def Free (T : Pool X) := ∀ b : Bool, T (fun _ => b)

def Pulls (p : Y → X) (S : Pool X) (T : Pool Y) :=
  ∀ a, S a → T (a ∘ p)

def Slice (p : X → X × X) :=
  (∃ x, p = fun y => (x, y)) ∨ (∃ y, p = fun x => (x, y))

def Below (o : X) (S : Pool (X × X)) :=
  ∀ a, S a → ∀ x y, a (x,o) = true → a (x,y) = true

/-- A positive prefix stays below every extension of the zero half. -/
theorem prefixStep {o : X} {S : Pool (X × X)} (low : Below o S)
    {a b} (op : Bool) (ha : S a) (hb : S b) : Below o (keep S (two op a b)) := by
  rintro w (hw | rfl)
  · exact low w hw
  · intro x y
    have ea := low a ha x y
    have eb := low b hb x y
    cases op <;> simp only [two, Bool.false_eq_true, ↓reduceIte, Bool.or_eq_true, Bool.and_eq_true]
    · exact Or.imp ea eb
    · exact And.imp ea eb

/-- Eliminate the first NOT. The slice is chosen before the pool in which
    the restricted positive prefix will be realized. -/
theorem reducePair {S : Pool (X × X)} {s q : Nat} {f : Wire (X × X)}
    {o : X} {F : Wire X} (h : Builds S s q f) (pos : 0 < q) (low : Below o S)
    (reject : F o = false) (out : ∀ x y, f (x,y) = (F x || F y)) :
    ∃ (p : X → X × X) (cost : Nat), Slice p ∧ cost ≤ s ∧
      ∀ T, Free T → Pulls p S T → Builds T cost (q-1) F := by
  induction h with
  | read => omega
  | @bin S a b s q f op ha hb tail ih =>
    obtain ⟨p, cost, sl, le, rest⟩ := ih pos (prefixStep low op ha hb) out
    refine ⟨p, cost+1, sl, Nat.succ_le_succ le, ?_⟩
    intro T free pull
    refine .bin op (pull _ ha) (pull _ hb) (rest _ (fun b => Or.inl (free b)) ?_)
    rintro w (hw | rfl)
    · exact Or.inl (pull _ hw)
    · exact Or.inr (by cases op <;> rfl)
  | @inv S a s q f ha tail ih =>
    by_cases bad : ∃ x, F x = false ∧ a (x,o) = true
    · obtain ⟨x, hx, hit⟩ := bad
      let p := fun y : X => (x,y)
      refine ⟨p, s, Or.inl ⟨x, rfl⟩, Nat.le_succ _, ?_⟩
      intro T free pull
      have hw : Covers p (fun _ => True) (keep S (flip a)) T := by
        rintro w (hw | rfl)
        · exact ⟨w ∘ p, pull _ hw, fun _ _ => rfl⟩
        · exact ⟨_, free false, fun y _ => by simp [p, flip, low a ha x y hit]⟩
      obtain ⟨g, hg, eg⟩ := simulate tail hw
      have eq : g = F := by
        funext y
        rw [eg y trivial]
        simp [p, out, hx]
      exact eq ▸ hg
    · let p := fun x : X => (x,o)
      refine ⟨p, s+1, Or.inr ⟨o, rfl⟩, Nat.le_refl _, ?_⟩
      intro T free pull
      have hw : Covers p (fun x => a (p x) = false) (keep S (flip a)) T := by
        rintro w (hw | rfl)
        · exact ⟨w ∘ p, pull _ hw, fun _ _ => rfl⟩
        · exact ⟨_, free true, fun x hx => by simp [flip, hx]⟩
      obtain ⟨g, hg, eg⟩ := simulate tail hw
      have eq : two false (a ∘ p) g = F := by
        funext x
        cases e : a (p x) with
        | false =>
          have h0 := eg x e
          simp only [two, Bool.false_eq_true, ↓reduceIte, Function.comp_apply, e, Bool.false_or]
          simpa [p, out, reject] using h0
        | true =>
          have h1 : F x = true := by
            cases ht : F x with
            | false => exact False.elim (bad ⟨x, ht, e⟩)
            | true => rfl
          simp [two, e, h1]
      exact eq ▸ appendOr hg (pull a ha)

/-- A seed together with its zero input and its available input wires. -/
structure Block where
  X : Type
  o : X
  S : Pool X
  F : Wire X
  free : Free S
  bottom : ∀ a, S a → ∀ x, a o = true → a x = true
  reject : F o = false

def Block.pair (I : Block) : Block where
  X := I.X × I.X
  o := (I.o, I.o)
  S := fun f => ∃ a, I.S a ∧ (f = a ∘ Prod.fst ∨ f = a ∘ Prod.snd)
  F := fun t => I.F t.1 || I.F t.2
  free := fun b => ⟨_, I.free b, Or.inl rfl⟩
  bottom := by
    rintro _ ⟨a, ha, rfl | rfl⟩ t
    · exact I.bottom _ ha t.1
    · exact I.bottom _ ha t.2
  reject := by simp [I.reject]

def copies (I : Block) : Nat → Block
  | 0 => I
  | k+1 => (copies I k).pair

theorem sliceWires (I : Block) {p : I.X → I.X × I.X} (hp : Slice p) :
    Pulls p I.pair.S I.S := by
  rcases hp with ⟨x, rfl⟩ | ⟨y, rfl⟩
  · rintro _ ⟨a, ha, rfl | rfl⟩
    · exact I.free (a x)
    · exact ha
  · rintro _ ⟨a, ha, rfl | rfl⟩
    · exact ha
    · exact I.free (a y)

theorem oneLevel (I : Block) {s q : Nat} (h : Builds I.pair.S s q I.pair.F) :
    ∃ t, t ≤ s ∧ Builds I.S t (q-1) I.F := by
  by_cases pos : 0 < q
  · have low : Below I.o I.pair.S := by
      rintro _ ⟨a, ha, rfl | rfl⟩ x y
      · exact fun eq => eq
      · exact I.bottom a ha y
    obtain ⟨p, t, sl, le, rest⟩ := reducePair h pos low I.reject (fun _ _ => rfl)
    exact ⟨t, le, rest I.S I.free (sliceWires I sl)⟩
  · let p := fun x : I.X => (x,I.o)
    have pull := sliceWires I (p := p) (Or.inr ⟨I.o, rfl⟩)
    have hw : Covers p (fun _ => True) I.pair.S I.S :=
      fun a ha => ⟨_, pull a ha, fun _ _ => rfl⟩
    obtain ⟨g, hg, eg⟩ := simulate h hw
    have eq : g = I.F := by
      funext x
      simpa [p, Block.pair, I.reject] using eg x trivial
    have sub : q-1 = q := by omega
    exact ⟨s, Nat.le_refl _, by rw [sub, ← eq]; exact hg⟩

/-- At most k NOT gates on the binary product of 2^k independent inputs.
    All the way down, the final positive circuit fits the initial total cost. -/
theorem extract (I : Block) (k : Nat) {s q : Nat}
    (h : Builds (copies I k).S s q (copies I k).F) (budget : q ≤ k) :
    ∃ t, t ≤ s ∧ Builds I.S t 0 I.F := by
  induction k generalizing s q with
  | zero =>
    have z : q = 0 := by omega
    subst q
    exact ⟨s, Nat.le_refl _, h⟩
  | succ k ih =>
    obtain ⟨t, le, ht⟩ := oneLevel (copies I k) h
    obtain ⟨u, le', hu⟩ := ih ht (by omega)
    exact ⟨u, Nat.le_trans le' le, hu⟩

#print axioms simulate
#print axioms reducePair
#print axioms extract

end NativeCheck
