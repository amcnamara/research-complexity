import Init

/- Exact equality of observations. X can be just the set of realised pairs. -/
namespace VisibleLabels

variable {X V S A : Type}

def AgreeThrough (view : X → V) (x y : X) : Prop :=
  ∀ (T : Type) (q : V → T), q (view x) = q (view y)

theorem agreeThrough_iff (view : X → V) (x y : X) :
    AgreeThrough view x y ↔ view x = view y :=
  ⟨fun h => h V id, fun h _ q => congrArg q h⟩

theorem full_iff (x y : S × A) :
    AgreeThrough id x y ↔ x.1 = y.1 ∧ x.2 = y.2 :=
  (agreeThrough_iff id x y).trans
    ⟨fun e => ⟨congrArg Prod.fst e, congrArg Prod.snd e⟩,
      fun h => Prod.ext h.1 h.2⟩

theorem hidden_iff (x y : S × A) :
    AgreeThrough Prod.snd x y ↔ x.2 = y.2 :=
  agreeThrough_iff Prod.snd x y

theorem two_labels {s t : S} (hne : s ≠ t) (a : A) :
    AgreeThrough Prod.snd (s, a) (t, a) ∧ ¬ AgreeThrough id (s, a) (t, a) :=
  ⟨(hidden_iff _ _).mpr rfl, fun h => hne ((full_iff _ _).mp h).1⟩

theorem two_point_control :
    AgreeThrough Prod.snd (false, ()) (true, ()) ∧
    ¬ AgreeThrough id (false, ()) (true, ()) :=
  two_labels (by intro e; cases e) ()

/- Renamings act on the actual domain. Only their action laws are needed. -/
structure Renamings (X : Type) where
  allowed : (X → X) → Prop
  identity : allowed id
  inverse : ∀ f, allowed f → ∃ g, allowed g ∧ ∀ x, g (f x) = x
  compose : ∀ f g, allowed f → allowed g → allowed (g ∘ f)

variable (G : Renamings X)

def orbit : Setoid X where
  r x y := ∃ g, G.allowed g ∧ g x = y
  iseqv := by
    constructor
    · exact fun x => ⟨id, G.identity, rfl⟩
    · rintro x _ ⟨f, hf, rfl⟩
      obtain ⟨g, hg, inv⟩ := G.inverse f hf
      exact ⟨g, hg, inv x⟩
    · rintro x _ _ ⟨f, hf, rfl⟩ ⟨g, hg, rfl⟩
      exact ⟨g ∘ f, G.compose f g hf hg, rfl⟩

def AgreeInvariant (x y : X) : Prop :=
  ∀ (T : Type) (q : X → T),
    (∀ g, G.allowed g → ∀ z, q (g z) = q z) → q x = q y

theorem invariant_iff (x y : X) :
    AgreeInvariant G x y ↔ ∃ g, G.allowed g ∧ g x = y := by
  constructor
  · intro h
    have eq := h (Quotient (orbit G)) (Quotient.mk (orbit G)) (by
      intro g hg z
      exact Eq.symm (Quotient.sound ⟨g, hg, rfl⟩))
    exact Quotient.exact eq
  · rintro ⟨g, hg, rfl⟩ T q hq
    exact (hq g hg x).symm

theorem fibers_iff (a : X → A)
    (preserve : ∀ g, G.allowed g → ∀ z, a (g z) = a z) :
    (∀ x y, a x = a y → AgreeInvariant G x y) ↔
    (∀ x y, a x = a y ↔ ∃ g, G.allowed g ∧ g x = y) := by
  constructor
  · intro h x y
    refine ⟨fun e => (invariant_iff G x y).mp (h x y e), ?_⟩
    rintro ⟨g, hg, rfl⟩
    exact (preserve g hg x).symm
  · exact fun h x y e => (invariant_iff G x y).mpr ((h x y).mp e)

theorem fixed_label {x y : X} (hne : x ≠ y)
    (fixed : ∀ g, G.allowed g → g x = x) : ¬ AgreeInvariant G x y := by
  intro h
  obtain ⟨g, hg, e⟩ := (invariant_iff G x y).mp h
  exact hne ((fixed g hg).symm.trans e)

#print axioms agreeThrough_iff
#print axioms full_iff
#print axioms hidden_iff
#print axioms two_labels
#print axioms two_point_control
#print axioms invariant_iff
#print axioms fibers_iff
#print axioms fixed_label

end VisibleLabels
