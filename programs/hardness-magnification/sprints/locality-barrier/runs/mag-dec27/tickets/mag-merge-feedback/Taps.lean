import Std

/- On the product of sparse choices, every nonconstant observed bit is
   a membership query in a laminar collection of subsets of the inputs.
   The empty choice produces false on every such query. -/
namespace FeedbackTaps
variable {W X : Type} (hit : W → X → Prop)

def sub (a b : W) : Prop := ∀ x, hit a x → hit b x

def laminar : Prop := ∀ a b x, hit a x → hit b x → sub hit a b ∨ sub hit b a

def leastAt (taps : List W) (x : X) (a : W) : Prop :=
  a ∈ taps ∧ hit a x ∧ ∀ b ∈ taps, hit b x → sub hit a b

theorem leastExists (lam : laminar hit) (taps : List W) (x : X)
    (seen : ∃ a ∈ taps, hit a x) : ∃ a, leastAt hit taps x a := by
  classical
  induction taps with
  | nil => simp at seen
  | cons h t ih =>
    by_cases rest : ∃ a ∈ t, hit a x
    · obtain ⟨a, ha, ax, low⟩ := ih rest
      by_cases starts : hit h x
      · rcases lam h a x starts ax with hsub | asub
        · refine ⟨h, by simp, starts, ?_⟩
          intro b hb bx
          rcases List.mem_cons.mp hb with e | bt
          · subst b
            exact fun _ e => e
          exact fun y hy => low b bt bx y (hsub y hy)
        · refine ⟨a, by simp [ha], ax, ?_⟩
          intro b hb bx
          rcases List.mem_cons.mp hb with e | bt
          · exact e.symm ▸ asub
          exact low b bt bx
      · refine ⟨a, by simp [ha], ax, ?_⟩
        intro b hb bx
        rcases List.mem_cons.mp hb with e | bt
        · exact (starts (e ▸ bx)).elim
        exact low b bt bx
    · obtain ⟨a, ha, ax⟩ := seen
      have eq : a = h := (List.mem_cons.mp ha).resolve_right
        (fun atail => rest ⟨a,atail,ax⟩)
      refine ⟨h, by simp, eq ▸ ax, ?_⟩
      intro b hb bx
      have bh := (List.mem_cons.mp hb).resolve_right (fun bt => rest ⟨b,bt,bx⟩)
      subst b
      exact fun _ e => e

/-- Distinguishing the empty input from every unit vector, and all unit
    vectors from each other, injects the raw labels into the selected taps. -/
theorem injection (lam : laminar hit) (taps : List W)
    (seen : ∀ x, ∃ a ∈ taps, hit a x)
    (distinct : ∀ x y, (∀ b ∈ taps, hit b x ↔ hit b y) → x = y) :
    ∃ f : X → W, (∀ x, f x ∈ taps) ∧ ∀ x y, f x = f y → x = y := by
  let f := fun x => Classical.choose (leastExists hit lam taps x (seen x))
  have spec (x : X) : leastAt hit taps x (f x) :=
    Classical.choose_spec (leastExists hit lam taps x (seen x))
  refine ⟨f, fun x => (spec x).1, ?_⟩
  intro x y e
  obtain ⟨_,hx,lx⟩ := spec x
  obtain ⟨_,hy,ly⟩ := spec y
  apply distinct x y
  intro b hb
  constructor
  · exact fun bx => lx b hb bx y (e.symm ▸ hy)
  · exact fun by' => ly b hb by' x (e ▸ hx)

#print axioms leastExists
#print axioms injection
end FeedbackTaps
