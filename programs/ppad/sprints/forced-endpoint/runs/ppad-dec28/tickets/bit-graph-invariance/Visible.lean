import Mathlib.Data.Fintype.EquivFin

namespace Visible

section Counterparts
variable {X U : Type}

structure Name (X U : Type) where
  x : X
  c : Bool
  r : Bool
  a : Bool
  u : U

/-- On the c = 1 slice write s, p for the padding outputs. At the
centre the h and f tests in p give ones off h₀, whereas at least one
mask in s gives a zero off h₀. -/
structure Data (X U : Type) where
  zero : U
  center : U
  clean : X → Bool
  s : X → Bool → Bool → U → U
  p : X → Bool → Bool → U → U
  nonzero : ∀ x a, p x false a center ≠ zero
  conflict : ∀ x a, s x true a center ≠ p x true a center

variable (d : Data X U) (o : X)

def origin : Name X U := ⟨o, false, false, false, d.zero⟩

def S (w : Name X U) : Name X U :=
  ⟨w.x, !w.c, w.r, w.a, if w.c then d.s w.x w.r w.a w.u else d.center⟩

def P (w : Name X U) : Name X U :=
  ⟨w.x, w.r ^^ (w.c && d.clean w.x), w.r, w.a,
   if w.c then d.p w.x w.r w.a w.u else if w.r then d.center else d.zero⟩

def valid (w : Name X U) : Prop :=
  P d (S d w) ≠ w ∨ (w ≠ origin d o ∧ S d (P d w) ≠ w)

theorem source :
    P d (origin d o) = origin d o ∧ S d (origin d o) ≠ origin d o ∧
    P d (S d (origin d o)) ≠ origin d o := by
  simp [P, S, origin, d.nonzero]

theorem invalid (w : Name X U) :
    ¬ valid d o w ↔ w.c = true ∧ w.r = true ∧ w.u = d.center ∧ d.clean w.x = true := by
  rcases w with ⟨x, c, r, a, u⟩
  cases c
  · simp only [valid, not_or, not_not]
    constructor
    · rintro ⟨fw, back⟩
      have neq : (⟨x, false, r, a, u⟩ : Name X U) ≠ origin d o := by
        intro h
        rw [h] at fw
        exact (source d o).2.2 fw
      have rev := not_not.mp (fun h => back ⟨neq, h⟩)
      cases r
      · have t := congrArg Name.c rev
        simp [P, S] at t
      · have t₁ := congrArg Name.u fw
        have t₂ := congrArg Name.u rev
        simp [P, S] at t₁ t₂
        exact False.elim (d.conflict x a (t₂.trans t₁.symm))
    · simp
  · cases r <;> cases hx : d.clean x <;> simp [valid, P, S, origin, hx, eq_comm]

end Counterparts

section Exposed
variable {I G W : Type} [Fintype I] [Fintype G]

/-- Designated output bits are different non-input functions.
A prefix implementing them, with no more gates than bits, exposes
a bijective labelling of every gate by its designated output. -/
theorem exposed (out : I → W → Bool) (gate : G → W → Bool)
    (distinct : Function.Injective out)
    (realizes : ∀ i, ∃ j, gate j = out i)
    (tight : Fintype.card G ≤ Fintype.card I) :
    ∃ mark : I → G, Function.Bijective mark ∧ ∀ i, gate (mark i) = out i := by
  let mark i := Classical.choose (realizes i)
  have eqn (i : I) : gate (mark i) = out i := Classical.choose_spec (realizes i)
  have inj : Function.Injective mark := by
    intro i j e
    apply distinct
    rw [← eqn, ← eqn, e]
  exact ⟨mark, (Fintype.bijective_iff_injective_and_card mark).2
    ⟨inj, Nat.le_antisymm (Fintype.card_le_of_injective mark inj) tight⟩, eqn⟩

end Exposed

section Private
variable {I C : Type}

/-- p records whether each private bit agrees with its target. -/
def tail (H : I → Prop) (K : C → Prop) (p : I → Prop) (x : C) :=
  K x ∧ ∀ i, H i → p i

/-- A gate with a tail and a private-independent input can produce
another tail only with identical private support, and activation of
the target must imply activation of the input. -/
theorem support (A B : I → Prop) (K L : C → Prop)
    (X : C → Bool) (table : Prop → Bool → Prop)
    (a : ∃ i, A i) (b : ∃ i, B i) (possible : ∃ x, K x)
    (identity : ∀ p x, tail A K p x ↔ table (tail B L p x) (X x)) :
    A = B ∧ ∀ x, K x → L x := by
  obtain ⟨i, ai⟩ := a
  obtain ⟨j, bj⟩ := b
  have disabled (x : C) : ¬ table False (X x) := by
    have off : ¬ tail B L (fun _ => False) x := fun h => h.2 j bj
    have eqn := identity (fun _ => False) x
    rw [propext (iff_false_intro off)] at eqn
    exact fun h => (eqn.mpr h).2 i ai
  have implies (p : I → Prop) (x : C) (h : tail A K p x) : tail B L p x := by
    by_contra hv
    have eqn := (identity p x).mp h
    rw [propext (iff_false_intro hv)] at eqn
    exact disabled x eqn
  have active (x : C) (h : K x) : tail B L A x :=
    implies A x ⟨h, fun _ ha => ha⟩
  refine ⟨?_, fun x h => (active x h).1⟩
  obtain ⟨x, hx⟩ := possible
  have left := active x hx
  have right : tail B L B x := ⟨left.1, fun _ hb => hb⟩
  have key := (identity A x).mp ⟨hx, fun _ ha => ha⟩
  rw [propext (iff_of_true left right)] at key
  have back := (identity B x).mpr key
  exact funext fun t => propext ⟨back.2 t, left.2 t⟩

end Private

section Checking
variable {W : Type}

/-- After assigning names by output positions, a test set hitting
every false binary equation between reference wires certifies the
entire candidate DAG. Wire numbers include inputs and constants.
The first alternative of legal applies to those supplied wires. -/
theorem checking (n : Nat) (actual ref : Nat → W → Bool) (tests : W → Prop)
    (legal : ∀ i, i < n → actual i = ref i ∨
        ∃ j k, j < i ∧ k < i ∧ ∃ op : Bool → Bool → Bool,
          ∀ x, actual i x = op (actual j x) (actual k x))
    (hits : ∀ i j k, i < n → j < i → k < i → ∀ op : Bool → Bool → Bool,
        (∀ x, tests x → ref i x = op (ref j x) (ref k x)) →
          ∀ x, ref i x = op (ref j x) (ref k x))
    (matchesOn : ∀ i, i < n → ∀ x, tests x → actual i x = ref i x) :
    ∀ i, i < n → actual i = ref i := by
  intro i
  induction i using Nat.strong_induction_on with
  | h i ih =>
    intro hi
    rcases legal i hi with e | ⟨j, k, hj, hk, op, rule⟩
    · exact e
    have full (x : W) : actual i x = op (ref j x) (ref k x) := by
      rw [rule, ih j hj (hj.trans hi), ih k hk (hk.trans hi)]
    have certified := hits i j k hi hj hk op
      (fun x hx => (matchesOn i hi x hx).symm.trans (full x))
    exact funext fun x => (full x).trans (certified x).symm

end Checking

#print axioms checking
#print axioms source
#print axioms invalid
#print axioms exposed
#print axioms support

end Visible
