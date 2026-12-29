import Mathlib.Logic.Basic

/- Product semantics, the actual low bit graph and the predicate tags.
   Types and functions here do not carry any running time assertion. -/
namespace Calibration

def Separates {U : Type} (V D H : U → Prop) : Prop :=
  (∀ w, V w → ¬ H w) ∧ (∀ w, D w → H w)

theorem complement_iff {U : Type} (V D : U → Prop) :
    Separates V D (fun w => ¬ V w) ↔ ¬ ∃ w, V w ∧ D w := by
  constructor
  · rintro ⟨_, cover⟩ ⟨w, v, d⟩
    exact cover w d v
  · exact fun h => ⟨fun _ v nv => nv v, fun w d v => h ⟨w, v, d⟩⟩

section Product

variable {Q : Type} {W : Q → Type} (R D : ∀ q, W q → Prop)

def both (w : ∀ q, W q) : Prop := (∀ q, R q (w q)) ∧ (∀ q, D q (w q))

theorem product_miss :
    (¬ ∃ w, both R D w) ↔ ∃ q, ¬ ∃ x, R q x ∧ D q x := by
  constructor
  · intro no
    apply Classical.byContradiction
    intro h
    have allRows : ∀ q, ∃ x, R q x ∧ D q x := by
      intro q
      exact Classical.byContradiction fun nq => h ⟨q, nq⟩
    have ok := Classical.skolem.mp allRows
    obtain ⟨w, hwd⟩ := ok
    exact no ⟨w, fun q => (hwd q).1, fun q => (hwd q).2⟩
  · rintro ⟨q, bad⟩ ⟨w, r, d⟩
    exact bad ⟨w q, r q, d q⟩

theorem any_network :
    (∃ H, Separates (fun w : ∀ q, W q => ∀ q, R q (w q))
                    (fun w => ∀ q, D q (w q)) H) ↔
    ∃ q, ¬ ∃ x, R q x ∧ D q x := by
  rw [← product_miss R D]
  constructor
  · rintro ⟨_, zero, cover⟩ ⟨w, r, d⟩
    exact zero w r (cover w d)
  · exact fun h => ⟨_, (complement_iff _ _).mpr h⟩

end Product

section Graph

variable {X : Type}

def succ (w : X × Bool) : X × Bool := (w.1, true)
def pred (w : X × Bool) : X × Bool := (w.1, false)

theorem all_nonzero (o : X) (w : X × Bool) :
    (pred (succ w) ≠ w ∨ (w ≠ (o, false) ∧ succ (pred w) ≠ w)) ↔
    w ≠ (o, false) := by
  rcases w with ⟨x, _ | _⟩ <;> simp [succ, pred]

end Graph

section Template

variable {Y Z : Type} [DecidableEq Z]

inductive Query (Y Z : Type) where
  | other : (Bool × Z → Bool) → Query Y Z
  | tag : Bool → Y → Bool → Query Y Z

variable (A : Bool → Y → Z → Bool) (o e : Z)

def color : Query Y Z → Bool × Z → Bool
  | .other f, w => f w
  | .tag i y s, w =>
    if w = (false, o) ∨ (w.1 = true ∧ A i y w.2 = false) then !s else s

def vote (j : Bool) : Query Y Z → Bool
  | .other f => f (false, e)
  | .tag i _ s => if i = j then !s else s

def misses (j : Bool) (q : Query Y Z) : Prop :=
  ¬ ∃ w : Bool × Z, w ≠ (false, o) ∧ color A o q w = vote e j q

theorem miss_tag (ne : e ≠ o) (i j s : Bool) (y : Y) :
    misses A o e j (.tag i y s) ↔ i = j ∧ ∀ z, A i y z = true := by
  constructor
  · intro bad
    have eq : i = j := by
      apply Classical.byContradiction
      intro ij
      exact bad ⟨(false, e), by simp [ne], by simp [vote, color, ne, ij]⟩
    refine ⟨eq, fun z => ?_⟩
    cases az : A i y z with
    | true => rfl
    | false =>
      exact False.elim (bad ⟨(true, z), by simp, by simp [color, vote, ← eq, az]⟩)
  · rintro ⟨rfl, row⟩ ⟨w, valid, hit⟩
    cases s <;> simp [color, vote, valid, row] at hit

theorem joint_iff {K : Type} (ne : e ≠ o) (j : Bool) (q : K → Query Y Z) :
    (∃ H, Separates (fun w : K → Bool × Z => ∀ k, w k ≠ (false, o))
          (fun w => ∀ k, color A o (q k) (w k) = vote e j (q k)) H) ↔
    ∃ k y s, q k = .tag j y s ∧ ∀ z, A j y z = true := by
  rw [any_network (W := fun _ : K => Bool × Z)
        (fun _ w => w ≠ (false, o))
        (fun k w => color A o (q k) w = vote e j (q k))]
  change (∃ k, misses A o e j (q k)) ↔ _
  constructor
  · rintro ⟨k, miss⟩
    cases qt : q k with
    | other f =>
      rw [qt] at miss
      exact False.elim (miss ⟨(false, e), by simp [ne], rfl⟩)
    | tag i y s =>
      rw [qt] at miss
      obtain ⟨rfl, row⟩ := (miss_tag A o e ne i j s y).mp miss
      exact ⟨k, y, s, qt, row⟩
  · rintro ⟨k, y, s, qt, row⟩
    refine ⟨k, ?_⟩
    rw [qt]
    exact (miss_tag A o e ne j j s y).mpr ⟨rfl, row⟩

def badAt (j : Bool) : Prop := ∃ q, misses A o e j q

theorem realized (ne : e ≠ o) (j : Bool) :
    badAt A o e j ↔ ∃ y, ∀ z, A j y z = true := by
  constructor
  · rintro ⟨q, miss⟩
    cases q with
    | other f => exact False.elim (miss ⟨(false, e), by simp [ne], rfl⟩)
    | tag i y s =>
      obtain ⟨rfl, row⟩ := (miss_tag A o e ne i j s y).mp miss
      exact ⟨y, row⟩
  · rintro ⟨y, row⟩
    exact ⟨.tag j y false, (miss_tag A o e ne j j false y).mpr ⟨rfl, row⟩⟩

theorem menu_iff (ne : e ≠ o) :
    (∃ j, ¬ badAt A o e j) ↔
    ¬ ((∃ y, ∀ z, A false y z = true) ∧ (∃ y, ∀ z, A true y z = true)) := by
  rw [← realized A o e ne false, ← realized A o e ne true]
  constructor
  · rintro ⟨_ | _, h⟩ ⟨l, r⟩
    · exact h l
    · exact h r
  · intro h
    by_cases b : badAt A o e false
    · exact ⟨true, fun r => h ⟨b, r⟩⟩
    · exact ⟨false, b⟩

end Template

section Reprint

variable {X : Type}

def exceptions (b : Bool) (u : X → Bool) (x : X) : Bool :=
  if u x then !b else b

/-- An extensional test fails somewhere exactly when a table of
    exceptions supported on invalid names suffices. -/
theorem exception_iff (R : X → Prop) (T : (X → Bool) → Bool) :
    (∃ c, ¬ ∃ x, R x ∧ c x = T c) ↔
    ∃ b u, (∀ x, u x = true → ¬ R x) ∧ T (exceptions b u) = !b := by
  constructor
  · rintro ⟨c, miss⟩
    let u : X → Bool := fun x => decide (c x = T c)
    have rewrite : exceptions (!(T c)) u = c := by
      funext x
      unfold exceptions u
      cases c x <;> cases T c <;> rfl
    refine ⟨!(T c), u, ?_, ?_⟩
    · intro x ux rx
      exact miss ⟨x, rx, of_decide_eq_true ux⟩
    · rw [rewrite]
      simp
  · rintro ⟨b, u, invalid, test⟩
    refine ⟨exceptions b u, ?_⟩
    rintro ⟨x, rx, hit⟩
    have no : u x ≠ true := fun h => invalid x h rx
    rw [test] at hit
    cases b <;> simp [exceptions, no] at hit

theorem shared_across_lengths (bad : Bool → Nat → Prop)
    (perLength : ∀ n, ¬ (bad false n ∧ bad true n))
    (persists : ∀ j n, bad j n → ∃ l, ∀ m, l ≤ m → bad j m) :
    ∃ j, ∀ n, ¬ bad j n := by
  by_cases h : ∃ n, bad false n
  · obtain ⟨n, hn⟩ := h
    obtain ⟨l, hl⟩ := persists false n hn
    refine ⟨true, ?_⟩
    intro k hk
    obtain ⟨r, hr⟩ := persists true k hk
    exact perLength (max l r) ⟨hl _ (Nat.le_max_left _ _), hr _ (Nat.le_max_right _ _)⟩
  · exact ⟨false, fun n hn => h ⟨n, hn⟩⟩

end Reprint

#print axioms exception_iff
#print axioms shared_across_lengths
#print axioms complement_iff
#print axioms product_miss
#print axioms any_network
#print axioms all_nonzero
#print axioms miss_tag
#print axioms joint_iff
#print axioms realized
#print axioms menu_iff

end Calibration
