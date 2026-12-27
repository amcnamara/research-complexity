import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Option

/- One path with arbitrary enabled binary relations.
   A step projects the other incident positions away. -/
namespace Hidden

abbrev Values := Bool → Prop
abbrev Link := Bool → Bool → Prop

def read {A : Type} (p : Values) (Y : Bool → A → Prop) (b : A) : Prop :=
  ∃ a, p a ∧ Y a b

def bad (p : Values) (alarm : Prop) : Prop := p false → alarm

theorem step (p : Values) (Y : Link) (alarm : Prop) (h : bad p alarm) :
    bad (read p Y) (alarm ∨ Y true false) := by
  rintro ⟨a, ha, hY⟩
  cases a with
  | false => exact Or.inl (h ha)
  | true => exact Or.inr hY

theorem leaf {A : Type} (p : Values) (Y : Bool → A → Prop)
    (alarm : Prop) (h : bad p alarm) (b : A) (hr : read p Y b) :
    alarm ∨ Y true b := by
  obtain ⟨a, ha, hY⟩ := hr
  cases a with
  | false => exact Or.inl (h ha)
  | true => exact Or.inr hY

theorem actual {A : Type} (p : Values) (Y : Bool → A → Prop)
    (a : Bool) (b : A) (hp : p a) (hy : Y a b) : read p Y b :=
  ⟨a, hp, hy⟩

theorem equivariant {A : Type} (p : Values) (Y : Bool → A → Prop)
    (s : Bool → Bool) (hs : ∀ a, s (s a) = a) (t : A → A) (b : A) :
    read (fun a => p (s a)) (fun a c => Y (s a) (t c)) b ↔ read p Y (t b) := by
  constructor
  · rintro ⟨a, hp, hy⟩
    exact ⟨s a, hp, hy⟩
  · rintro ⟨a, hp, hy⟩
    exact ⟨s a, by simpa only [hs] using hp, by simpa only [hs] using hy⟩

/- The output-only components of the frozen subgraph.
   Components have disjoint raw inputs, so signals in distinct ones
   may be assigned their respective values independently. -/
theorem cuts_meet {X : Type} (f g : X → Prop)
    (nested : (∀ x, f x → g x) ∨ (∀ x, g x → f x))
    (nf : (∃ x, f x) ∧ ∃ x, ¬ f x) (ng : (∃ x, g x) ∧ ∃ x, ¬ g x) :
    ¬ (∀ x y, ∃ z, (f z ↔ f x) ∧ (g z ↔ g y)) := by
  intro cross
  rcases nf with ⟨⟨a, ha⟩, ⟨b, hb⟩⟩
  rcases ng with ⟨⟨c, hc⟩, ⟨d, hd⟩⟩
  rcases nested with h | h
  · obtain ⟨z, hf, hg⟩ := cross a d
    exact hd (hg.mp (h z (hf.mpr ha)))
  · obtain ⟨z, hf, hg⟩ := cross b c
    exact hb (hf.mp (h z (hg.mpr hc)))

theorem output_bound {C W : Type} [Fintype C] [Fintype W]
    (cut : C → Prop) (uses : C → W → Prop)
    (pivotal : ∀ i, cut i ∨ ∃ w, uses i w)
    (oneCut : ∀ i j, cut i → cut j → i = j)
    (oneDecision : ∀ w i j, uses i w → uses j w → i = j) :
    Fintype.card C ≤ Fintype.card W + 1 := by
  classical
  let tag : C → Option W := fun i =>
    if h : ∃ w, uses i w then some h.choose else none
  have hsome : ∀ i w, tag i = some w → uses i w := by
    intro i w
    unfold tag
    split
    · next h => intro he; cases he; exact h.choose_spec
    · intro he; cases he
  have hnone : ∀ i, tag i = none → cut i := by
    intro i he
    rcases pivotal i with hi | hi
    · exact hi
    · simp [tag, hi] at he
  have inj : Function.Injective tag := by
    intro i j eq
    cases e : tag j with
    | none => exact oneCut i j (hnone i (eq.trans e)) (hnone j e)
    | some w => exact oneDecision w i j (hsome i w (eq.trans e)) (hsome j w e)
  simpa using Fintype.card_le_of_injective tag inj

theorem extra (n L f lost s sH s0 : Nat) (hn : L ≤ n)
    (hf : 8*n + 11*L + 5 ≤ f) (hl : lost ≤ 2*L + 1)
    (hc : sH + f ≤ s + lost) (hu : s0 + 1 ≤ sH + 4*n + 12*L) :
    s0 + 4*n + 5 ≤ s + 3*L ∧ s0 + n + 5 ≤ s := by
  omega

#print axioms step
#print axioms leaf
#print axioms actual
#print axioms equivariant
#print axioms cuts_meet
#print axioms output_bound
#print axioms extra

end Hidden
