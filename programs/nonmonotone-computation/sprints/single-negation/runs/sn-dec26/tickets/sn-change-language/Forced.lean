import Mathlib.Data.Set.Basic

/-!
The set P indexes proofs. Everything is stated for arbitrary proof collections,
including distinct proofs of the same support. Small rectangles play no role
in the necessity statements.
-/
namespace ChangeLanguage

variable {X P : Type}

def enabled (S : P → Set X) (K : P → Prop) (x : Set X) : Prop :=
  ∃ p, K p ∧ S p ⊆ x

def maximal (S : P → Set X) (f : Set X → Prop) (p : P) : Prop := f (S p)

theorem accepted_sound {S : P → Set X} {K : P → Prop} {A f : Set X → Prop}
    (cov : ∀ x, (A x ∨ enabled S K x) ↔ f x) (p : P) (hp : K p) :
    maximal S f p :=
  (cov (S p)).mp (Or.inr ⟨p, hp, Set.Subset.rfl⟩)

theorem maximal_covers {S : P → Set X} {K : P → Prop} {A f : Set X → Prop}
    (inc : Monotone f) (cov : ∀ x, (A x ∨ enabled S K x) ↔ f x) (x : Set X) :
    (A x ∨ enabled S (maximal S f) x) ↔ f x := by
  constructor
  · rintro (a | ⟨p, hp, hpx⟩)
    · exact (cov x).mp (Or.inl a)
    · exact inc hpx hp
  · intro fx
    rcases (cov x).mpr fx with a | ⟨p, hp, hpx⟩
    · exact Or.inl a
    · exact Or.inr ⟨p, accepted_sound cov p hp, hpx⟩

/-- The existence question when the new language has no price constraint.
The upward closure of the misses is implicit in monotonicity of J. -/
theorem change_criterion {S : P → Set X} {K : P → Prop} {A f J : Set X → Prop}
    (inc : Monotone f) (cov : ∀ x, (A x ∨ enabled S K x) ↔ f x) :
    (∃ L : P → Prop, (∀ x, (A x ∨ enabled S L x) ↔ f x) ∧
      (∀ x, J x → enabled S L x) ∧ (∀ x, (A x ∨ J x) ↔ f x)) ↔
    ((∀ x, f x → ¬ A x → J x) ∧ (∀ x, J x → enabled S (maximal S f) x)) := by
  constructor
  · rintro ⟨L, ok, sub, agree⟩
    refine ⟨fun x fx off => ((agree x).mpr fx).resolve_left off, ?_⟩
    intro x jx
    obtain ⟨p, hp, hpx⟩ := sub x jx
    exact ⟨p, accepted_sound ok p hp, hpx⟩
  · rintro ⟨lo, hi⟩
    have ok := maximal_covers inc cov
    refine ⟨maximal S f, ok, hi, fun x => ?_⟩
    constructor
    · exact fun hj => (ok x).mp (hj.imp_right (hi x))
    · intro fx
      by_cases a : A x
      · exact Or.inl a
      · exact Or.inr (lo x fx a)

/-- For the default guard-zero rule, the enabled answer only depends on
the function produced and the increasing guard, even with repeated inputs. -/
theorem guard_zero {S : P → Set X} {B G : Set X → Prop}
    (prod : ∀ x, B x ↔ ∃ p, S p ⊆ x) (inc : Monotone G) (x : Set X) :
    enabled S (fun p => ¬ G (S p)) x ↔ ∃ y, y ⊆ x ∧ B y ∧ ¬ G y := by
  constructor
  · rintro ⟨p, low, sub⟩
    exact ⟨S p, sub, (prod _).mpr ⟨p, Set.Subset.rfl⟩, low⟩
  · rintro ⟨y, sub, by', low⟩
    obtain ⟨p, py⟩ := (prod y).mp by'
    exact ⟨p, fun g => low (inc py g), py.trans sub⟩

/-- Before constant folding the one cofactor, the proofs at the zero
pin still exist, with support satisfying A. This last fact is the
syntax premise 'retain'. Without it, producing B alone may lose them. -/
theorem retaining_A {S : P → Set X} {A B G f : Set X → Prop}
    (prod : ∀ x, B x ↔ ∃ p, S p ⊆ x)
    (retain : ∀ x, A x → ∃ p, S p ⊆ x ∧ A (S p))
    (decide : ∀ x, f x ↔ A x ∨ (B x ∧ ¬ G x))
    (inc : Monotone f) (pos : Monotone G) (x : Set X) :
    enabled S (maximal S f) x ↔ f x := by
  constructor
  · rintro ⟨p, hp, sub⟩
    exact inc sub hp
  · intro fx
    rcases (decide x).mp fx with ax | ⟨bx, low⟩
    · obtain ⟨p, sub, a⟩ := retain x ax
      exact ⟨p, (decide _).mpr (Or.inl a), sub⟩
    · obtain ⟨p, sub⟩ := (prod x).mp bx
      have b : B (S p) := (prod _).mpr ⟨p, Set.Subset.rfl⟩
      exact ⟨p, (decide _).mpr (Or.inr ⟨b, fun g => low (pos sub g)⟩), sub⟩

/-- An input that admits just this proof and is outside the zero cofactor
completely determines its acceptance, even for tag-dependent languages. -/
theorem forced {S : P → Set X} {K : P → Prop} {A f : Set X → Prop}
    (cov : ∀ x, (A x ∨ enabled S K x) ↔ f x)
    (p : P) (alone : ∀ t, S t ⊆ S p → t = p) (off : ¬ A (S p)) :
    K p ↔ f (S p) := by
  refine ⟨accepted_sound cov p, fun fp => ?_⟩
  obtain ⟨t, ht, sub⟩ := ((cov (S p)).mpr fp).resolve_left off
  exact alone t sub ▸ ht

/-- Every replacement has to separate the prescribed inputs, even if other
inputs admit many possible acceptance choices. -/
theorem obligations {S : P → Set X} {K : P → Prop} {A f J : Set X → Prop}
    (cov : ∀ x, (A x ∨ enabled S K x) ↔ f x)
    (lo : ∀ x, (A x ∨ J x) ↔ f x) (hi : ∀ x, J x → enabled S K x)
    (x y : Set X) (fx : f x) (ax : ¬A x)
    (bad : ∀ p, S p ⊆ y → ¬ f (S p)) : J x ∧ ¬ J y := by
  refine ⟨((lo x).mpr fx).resolve_left ax, fun jy => ?_⟩
  obtain ⟨p, hp, sub⟩ := hi y jy
  exact bad p sub (accepted_sound cov p hp)

/-- Exact criterion for the one-extra-gate producer, in support terms.
No condition on the fan-out or distinctness of the two proofs. -/
theorem doubled (S : P → Set X) (f : Set X → Prop) (inc : Monotone f)
    (x : Set X) :
    let T : P × P → Set X := fun t => S t.1 ∪ S t.2
    (enabled T (maximal T f) x ↔ f x) ↔
      (f x → ∃ p q, S p ⊆ x ∧ S q ⊆ x ∧ f (S p ∪ S q)) := by
  dsimp only
  constructor
  · intro h fx
    obtain ⟨⟨p, q⟩, hpq, sub⟩ := h.mpr fx
    exact ⟨p, q, (Set.union_subset_iff.mp sub).1, (Set.union_subset_iff.mp sub).2, hpq⟩
  · intro h
    constructor
    · rintro ⟨⟨p, q⟩, hit, sub⟩
      exact inc sub hit
    · intro fx
      obtain ⟨p, q, hp, hq, hit⟩ := h fx
      exact ⟨(p, q), hit, Set.union_subset hp hq⟩

#print axioms accepted_sound
#print axioms maximal_covers
#print axioms change_criterion
#print axioms guard_zero
#print axioms retaining_A
#print axioms forced
#print axioms obligations
#print axioms doubled
end ChangeLanguage
