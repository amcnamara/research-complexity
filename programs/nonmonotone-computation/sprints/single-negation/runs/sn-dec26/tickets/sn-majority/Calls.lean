import Std

/- Deterministic implications used in (2), (6), (7) and Section 5 of proof.md.
   No hypothesis on monotonicity across different targets. -/
namespace TotalCalls

abbrev Word (I : Type) := I → Prop
abbrev Bit (I : Type) := Word I → Prop
variable {I J : Type}

def le (x y : Word I) := ∀ i, x i → y i
def positive (g : Bit I) := ∀ x y, le x y → g x → g y
def up (x : Word I) : Bit I := fun w => le x w
def outside (y : Word I) : Bit I := fun w => ¬le w y

def replies (g h k : Bit I) (u v : Word I) : Prop :=
  ((g u ∧ h u) → (g v ∧ k v)) ∧ ((g u ∨ h u) → (g v ∨ k v))

def exposed (g : Bit I) (x y u v : Word I) :=
  (g u ∧ le u y) ∨ (¬g v ∧ le x v)

theorem site {g : Bit I} (pos : positive g) {x y u v : Word I} (order : le u v)
    (safe : ¬exposed g x y u v) : replies g (up x) (outside y) u v := by
  constructor
  · rintro ⟨gu,_⟩
    exact ⟨pos _ _ order gu,fun vy => safe (.inl ⟨gu,fun i a => vy i (order i a)⟩)⟩
  intro h
  by_cases gv : g v
  · exact .inl gv
  apply False.elim
  cases h with
  | inl gu => exact gv (pos _ _ order gu)
  | inr hx => exact safe (.inr ⟨gv,fun i a => order i (hx i a)⟩)

/-- The queries and output refer to actual runs. At ordered starting wires,
    a prefix of ordered replies forces the next queries to be ordered, and
    a full ordered transcript forces the output order. -/
structure Body (g : Bit I) (c : Bit J) where
  n : Nat
  ask : Bit I → Word J → Nat → Word I
  out : Bit I → Bit J
  step : ∀ h k p r, le p r → (¬c p → ¬c r) → ∀ i, i < n →
    (∀ j, j < i → replies g h k (ask h p j) (ask k r j)) →
    le (ask h p i) (ask k r i)
  finish : ∀ h k p r, le p r → (¬c p → ¬c r) →
    (∀ j, j < n → replies g h k (ask h p j) (ask k r j)) → out h p → out k r

variable {g : Bit I} {c : Bit J} (B : Body g c) (x y : Word I)

def bad (p r : Word J) :=
  ∃ i, i < B.n ∧ exposed g x y (B.ask (up x) p i) (B.ask (outside y) r i)

theorem first (pos : positive g) (p r : Word J) (order : le p r) (extra : ¬c p → ¬c r)
    (yes : B.out (up x) p) (no : ¬B.out (outside y) r) : bad B x y p r := by
  apply Classical.byContradiction
  intro safe
  apply no
  apply B.finish _ _ _ _ order extra _ yes
  intro i
  induction i using Nat.strongRecOn with
  | ind i ih =>
    intro hi
    have ord := B.step (up x) (outside y) _ _ order extra i hi (fun j hj =>
      ih j hj (Nat.lt_trans hj hi))
    exact site pos ord (fun e => safe ⟨i,hi,e⟩)

/-- At any misclassified intermediate point, one new run suffices.
    Full monotonicity is used on exactly one side. -/
theorem interpolate (pos : positive g)
    (mx : positive (B.out (up x))) (my : positive (B.out (outside y)))
    (p r : Word J) (yes : B.out (up x) p) (no : ¬B.out (outside y) r)
    (D : Word I → Word J) (mono : ∀ a b, le a b → le (D a) (D b))
    (left : le p (D x)) (right : le (D y) r) (z : Word I)
    (xz : le x z) (zy : le z y) (miss : ¬(c (D z) ↔ g z)) :
    (¬g z ∧ bad B x y (D z) r) ∨ (g z ∧ bad B x y p (D z)) := by
  have lo : le p (D z) := fun i a => mono _ _ xz i (left i a)
  have hi : le (D z) r := fun i a => right i (mono _ _ zy i a)
  by_cases gz : g z
  · have off : ¬c (D z) := fun cz => miss ⟨fun _ => gz,fun _ => cz⟩
    exact .inr ⟨gz,first B x y pos _ _ lo (fun _ => off) yes
      (fun a => no (my _ _ hi a))⟩
  have ex : ¬c (D z) → ¬c r := by
    intro off _
    exact miss ⟨fun cz => False.elim (off cz),fun h => False.elim (gz h)⟩
  exact .inl ⟨gz,first B x y pos _ _ hi ex (mx _ _ lo yes) no⟩

/-- A term with more incident witnesses than exceptions has an unspoiled one.
    The witness may depend on the port. -/
theorem witness {α : Type} (l : List α) (hit exception : α → Bool)
    (more : (l.filter exception).length < (l.filter hit).length) :
    ∃ a, a ∈ l ∧ hit a = true ∧ exception a = false := by
  apply Classical.byContradiction
  intro none
  have bound : l.countP hit ≤ l.countP exception := by
    apply List.countP_mono_left
    intro a mem yes
    cases h : exception a with
    | false => exact False.elim (none ⟨a,mem,yes,h⟩)
    | true => rfl
  rw [List.countP_eq_length_filter,List.countP_eq_length_filter] at bound
  omega

/-- Fix a surviving upper endpoint. "live i" includes incidence and avoidance
    of the union of local bad events, after the first i calls. A port witness
    need only be live before the current call. -/
theorem successive {α : Type} (port : Nat → Type) (live : Nat → α → Prop)
    (P : ∀ i, α → Word (port i)) (R H : ∀ i, Word (port i))
    (order : Nat → α → Prop)
    (shrink : ∀ i x, live (i+1) x → live i x)
    (input : ∀ i x, live i x → (∀ j, j < i → order j x) → le (P i x) (R i))
    (support : ∀ i a, H i a → ∃ x, live i x ∧ P i x a)
    (localStep : ∀ i x, live (i+1) x → le (H i) (R i) → order i x)
    (n : Nat) : ∀ x, live n x → ∀ j, j < n → order j x := by
  induction n with
  | zero => intro x _ j h; omega
  | succ i ih =>
    intro x hx j hj
    by_cases earlier : j < i
    · exact ih x (shrink i x hx) j earlier
    have eq : j = i := by omega
    subst j
    apply localStep i x hx
    intro a high
    obtain ⟨w,kept,on⟩ := support i a high
    exact input i w kept (ih w kept) a on

#print axioms site
#print axioms first
#print axioms interpolate
#print axioms witness
#print axioms successive
end TotalCalls
