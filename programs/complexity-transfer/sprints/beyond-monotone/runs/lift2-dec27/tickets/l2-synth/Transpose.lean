import Covers

/-!
A list is one topologically ordered bank, newest signal first.
A producer can be used in both orientations. There is only one old list
at the step where its two uses are selected.
-/
namespace SwapBudget

structure Rules (α : Type) where
  free : α → Prop
  two : α → α → α → Prop
  one : α → α → Prop

variable {α β : Type}

def Has (p : Rules α) (l : List α) (a : α) : Prop := p.free a ∨ a ∈ l

inductive Run (p : Rules α) : Nat → Nat → List α → Prop
  | initial : Run p 0 0 []
  | pair {b u l x y z} : Run p b u l → Has p l x → Has p l y →
      p.two x y z → Run p (b+1) u (z :: l)
  | single {b u l x z} : Run p b u l → Has p l x →
      p.one x z → Run p b (u+1) (z :: l)

def Meets (p : Rules α) (b u : Nat) (goal : α → Prop) : Prop :=
  ∃ l, Run p b u l ∧ ∃ x, Has p l x ∧ goal x

variable {p : Rules α} {q : Rules β} {rel : α → β → Prop}

structure Model (p : Rules α) (q : Rules β) (rel : α → β → Prop) : Prop where
  base : ∀ a, p.free a → ∃ c, q.free c ∧ rel a c
  pair : ∀ a b c x y, p.two a b c → rel a x → rel b y →
    ∃ z, q.two x y z ∧ rel c z
  single : ∀ a c x, p.one a c → rel a x → ∃ z, q.one x z ∧ rel c z

def Fits (p : Rules α) (q : Rules β) (rel : α → β → Prop)
    (l : List α) (r : List β) : Prop :=
  ∀ a, Has p l a → ∃ x, Has q r x ∧ rel a x

theorem extend {l r a x} (fit : Fits p q rel l r) (hit : rel a x) :
    Fits p q rel (a :: l) (x :: r) := by
  intro c hc
  have step : c = a ∨ Has p l c := by
    rcases hc with h | h
    · exact .inr (.inl h)
    · exact (List.mem_cons.mp h).imp_right Or.inr
  rcases step with rfl | tail
  · exact ⟨x, .inr List.mem_cons_self, hit⟩
  obtain ⟨z, hz, link⟩ := fit c tail
  exact ⟨z, hz.imp_right (List.mem_cons_of_mem x), link⟩

theorem translate (m : Model p q rel) {b u l} (run : Run p b u l) :
    ∃ r, Run q b u r ∧ Fits p q rel l r := by
  induction run with
  | initial =>
    refine ⟨[], .initial, ?_⟩
    intro a ha
    obtain ⟨x, f, h⟩ := m.base a (ha.resolve_right (List.not_mem_nil))
    exact ⟨x, .inl f, h⟩
  | pair _ h₁ h₂ gate ih =>
    obtain ⟨r, hr, fit⟩ := ih
    obtain ⟨x, hx, rx⟩ := fit _ h₁
    obtain ⟨y, hy, ry⟩ := fit _ h₂
    obtain ⟨z, hz, rz⟩ := m.pair _ _ _ x y gate rx ry
    exact ⟨z :: r, .pair hr hx hy hz, extend fit rz⟩
  | single _ h₁ gate ih =>
    obtain ⟨r, hr, fit⟩ := ih
    obtain ⟨x, hx, rx⟩ := fit _ h₁
    obtain ⟨z, hz, rz⟩ := m.single _ _ x gate rx
    exact ⟨z :: r, .single hr hx hz, extend fit rz⟩

theorem transfer (m : Model p q rel) {b u} {goal : α → Prop} {target : β → Prop}
    (good : ∀ a x, goal a → rel a x → target x) (h : Meets p b u goal) :
    Meets q b u target := by
  obtain ⟨l, run, a, ha, done⟩ := h
  obtain ⟨r, hr, fit⟩ := translate m run
  obtain ⟨x, hx, hit⟩ := fit a ha
  exact ⟨r, hr, x, hx, good a x done hit⟩

abbrev Bit (W : Type) := W → Prop
abbrev Box (W : Type) := Bit W × Bit W

variable {W I : Type} (coord : I → Bit W)

def covers (R : Box W) (x y : W) := R.1 x ∧ R.2 y
def separates (R : Box W) (f : Bit W) := LiftCover.separates R.1 R.2 f
def rect (f : Bit W) : Box W := (f, fun y => ¬f y)

def dag : Rules (Box W) where
  free R := ∃ i, separates R (coord i)
  two A B R := ∀ x y, covers R x y → covers A x y ∨ covers B x y
  one A R := ∀ x y, covers R x y → covers A y x

-- A paid projection can be dropped. This permits exact budget accounting.
def gates : Rules (Bit W) where
  free f := (∃ i, f = coord i) ∨ f = (fun _ => True) ∨ f = (fun _ => False)
  two f g h := h = f ∨ h = g ∨ h = (fun x => f x ∧ g x) ∨ h = (fun x => f x ∨ g x)
  one f h := h = (fun x => ¬f x)

theorem buildGates : Model (dag coord) (gates coord) separates := by
  constructor
  · rintro R ⟨i, h⟩
    exact ⟨coord i, .inl ⟨i, rfl⟩, h⟩
  · intro A B R f g join ha hb
    have hh : ∀ x y, R.1 x → R.2 y → (f x ∧ ¬f y) ∨ (g x ∧ ¬g y) := by
      intro x y hx hy
      rcases join x y ⟨hx, hy⟩ with h | h
      · exact .inl (ha x y h.1 h.2)
      · exact .inr (hb x y h.1 h.2)
    rcases LiftCover.binary_join R.1 R.2 f g hh with h | h | h | h
    · exact ⟨_, .inl rfl, h⟩
    · exact ⟨_, .inr (.inl rfl), h⟩
    · exact ⟨_, .inr (.inr (.inl rfl)), h⟩
    · exact ⟨_, .inr (.inr (.inr rfl)), h⟩
  · intro A R f swap ha
    refine ⟨fun x => ¬f x, rfl, ?_⟩
    intro x y hx hy
    have rev := swap x y ⟨hx, hy⟩
    have ok := ha y x rev.1 rev.2
    exact ⟨ok.2, fun h => h ok.1⟩

theorem buildDAG [Nonempty I] :
    Model (gates coord) (dag coord) (fun f R => R = rect f) := by
  classical
  constructor
  · intro f hf
    obtain ⟨i⟩ := ‹Nonempty I›
    refine ⟨rect f, ?_, rfl⟩
    rcases hf with ⟨j, rfl⟩ | rfl | rfl
    · exact ⟨j, fun _ _ hx hy => ⟨hx, hy⟩⟩
    · exact ⟨i, fun _ _ _ hy => (hy trivial).elim⟩
    · exact ⟨i, fun _ _ hx _ => False.elim hx⟩
  · rintro f g h A B rule rfl rfl
    refine ⟨rect h, ?_, rfl⟩
    rcases rule with rfl | rfl | rfl | rfl
    · exact fun _ _ hxy => .inl hxy
    · exact fun _ _ hxy => .inr hxy
    · rintro x y ⟨⟨fx, gx⟩, offBit⟩
      by_cases fy : f y
      · exact .inr ⟨gx, fun gy => offBit ⟨fy, gy⟩⟩
      · exact .inl ⟨fx, fy⟩
    · rintro x y ⟨fx | gx, offBit⟩
      · exact .inl ⟨fx, fun fy => offBit (.inl fy)⟩
      · exact .inr ⟨gx, fun gy => offBit (.inr gy)⟩
  · rintro f h A rfl rfl
    exact ⟨_, fun _ _ hxy => ⟨Classical.byContradiction hxy.2, hxy.1⟩, rfl⟩

theorem costs [Nonempty I] (b u : Nat) (root : Box W) :
    Meets (dag coord) b u (fun R => ∀ x y, covers root x y → covers R x y) ↔
    Meets (gates coord) b u (separates root) := by
  constructor
  · apply transfer (buildGates coord)
    intro R f top sep x y hx hy
    have both := top x y ⟨hx, hy⟩
    exact sep x y both.1 both.2
  · apply transfer (buildDAG coord)
    rintro f R sep rfl x y h
    exact sep x y h.1 h.2

#print axioms costs
end SwapBudget
