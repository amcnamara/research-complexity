import Std

/- An isomorphism on the marked balls and two outside reserves suffice for
   the two-variable game. No cardinal arithmetic or finite graph API needed. -/
namespace Degree

structure Graph (A J : Type) where
  edge : A → A → Prop
  sym : ∀ {x y}, edge x y → edge y x
  ir : ∀ {x}, ¬ edge x x
  center : A → Prop
  flag : J → A → Prop
  atCenter : ∀ {j x}, flag j x → center x

variable {A B J : Type} {q : Nat}

namespace Graph
variable (G : Graph A J)

def pos (x : A) : Prop := ∃ y, G.edge x y

def near : Nat → A → Prop
  | 0 => G.center
  | i+1 => fun x => near i x ∨ ∃ y, G.edge x y ∧ near i y

theorem larger {i j : Nat} (le : i ≤ j) {x : A} (h : G.near i x) : G.near j x := by
  induction le with
  | refl => exact h
  | step _ ih => exact Or.inl ih

theorem apart {i : Nat} {x y : A} (far : ¬ G.near (i+1) x) (hy : G.near i y) :
    x ≠ y ∧ ¬ G.edge x y := by
  refine ⟨fun eq => far (Or.inl (eq.symm ▸ hy)), ?_⟩
  exact fun e => far (Or.inr ⟨y, e, hy⟩)

def room (q : Nat) (P : A → Prop) : Prop :=
  ∀ x, ∃ y, P y ∧ ¬ G.near q y ∧ x ≠ y ∧ ¬ G.edge x y

end Graph

def reserve (G : Graph A J) (H : Graph B J) (q : Nat) (P : A → Prop) (Q : B → Prop) :=
  ((∀ x, P x → G.center x) ∧ (∀ x, Q x → H.center x)) ∨ (G.room q P ∧ H.room q Q)

variable {G : Graph A J} {H : Graph B J}

theorem reserve.flip {P : A → Prop} {Q : B → Prop}
    (r : reserve G H q P Q) : reserve H G q Q P :=
  r.elim (fun h => Or.inl h.symm) (fun h => Or.inr h.symm)

theorem reserve.useFar {P : A → Prop} {Q : B → Prop}
    (r : reserve G H q P Q) {i : Nat} (le : i ≤ q) {y : A}
    (hy : ¬ G.near i y) (p : P y) (x' : B) :
    ∃ y', Q y' ∧ ¬ H.near i y' ∧ x' ≠ y' ∧ ¬ H.edge x' y' := by
  rcases r with h | h
  · exact (hy (G.larger (Nat.zero_le i) (h.1 y p))).elim
  obtain ⟨y', b, far, ne, non⟩ := h.2 x'
  exact ⟨y', b, fun a => far (H.larger le a), ne, non⟩

/-- Correspondence on the balls, including preservation of every smaller layer.
    A boundary point at distance q+1 has an inward neighbor. -/
structure View (G : Graph A J) (H : Graph B J) (q : Nat) where
  iso : A → B → Prop
  left : ∀ {x}, G.near (q+1) x → ∃ x', iso x x'
  right : ∀ {x'}, H.near (q+1) x' → ∃ x, iso x x'
  layer : ∀ {x x' i}, iso x x' → i ≤ q+1 → (G.near i x ↔ H.near i x')
  status : ∀ {x x'}, iso x x' → (G.pos x ↔ H.pos x')
  named : ∀ {x x' j}, iso x x' → (G.flag j x ↔ H.flag j x')
  pair : ∀ {x x' y y'}, iso x x' → iso y y' →
    (x = y ↔ x' = y') ∧ (G.edge x y ↔ H.edge x' y')
  live : reserve G H q G.pos H.pos
  dead : reserve G H q (fun x => ¬ G.pos x) (fun x => ¬ H.pos x)

namespace View
variable (V : View G H q)

def rev : View H G q where
  iso x' x := V.iso x x'
  left := V.right
  right := V.left
  layer h le := (V.layer h le).symm
  status h := (V.status h).symm
  named h := (V.named h).symm
  pair h g := ⟨(V.pair h g).1.symm, (V.pair h g).2.symm⟩
  live := V.live.flip
  dead := V.dead.flip

/-- Keep any exact match, or remember only isolation status beyond the current layer. -/
def link (i : Nat) (x : A) (x' : B) :=
  V.iso x x' ∨ (¬ G.near i x ∧ ¬ H.near i x' ∧ (G.pos x ↔ H.pos x'))

variable {V} {i : Nat} {x y : A} {x' y' : B}

theorem reverse (h : V.link i x x') : V.rev.link i x' x := by
  rcases h with h | ⟨a, b, c⟩
  · exact Or.inl h
  · exact Or.inr ⟨b, a, c.symm⟩

theorem relax (h : V.link (i+1) x x') : V.link i x x' := by
  rcases h with h | ⟨a, b, c⟩
  · exact Or.inl h
  · exact Or.inr ⟨fun hx => a (Or.inl hx), fun hx => b (Or.inl hx), c⟩

theorem flags (h : V.link i x x') (j : J) : G.flag j x ↔ H.flag j x' := by
  rcases h with h | ⟨a, b, _⟩
  · exact V.named h
  exact ⟨fun p => (a (G.larger (Nat.zero_le i) (G.atCenter p))).elim,
         fun p => (b (H.larger (Nat.zero_le i) (H.atCenter p))).elim⟩

theorem backLink (h : V.rev.link i x' x) : V.link i x x' := by
  rcases h with h | ⟨a, b, c⟩
  · exact Or.inl h
  · exact Or.inr ⟨b, a, c.symm⟩

theorem move (bound : i+1 ≤ q) (h : V.link (i+1) x x') (z : A) :
    ∃ z', V.link i z z' ∧ (x = z ↔ x' = z') ∧ (G.edge x z ↔ H.edge x' z') := by
  by_cases same : x = z
  · subst z
    exact ⟨x', relax h, by simp, iff_of_false G.ir H.ir⟩
  by_cases close : G.near i z
  · obtain ⟨z', m⟩ := V.left (G.larger (by omega : i ≤ q+1) close)
    refine ⟨z', Or.inl m, ?_⟩
    rcases h with h | ⟨a,b,_⟩
    · exact V.pair h m
    have u := G.apart a close
    have v := H.apart b ((V.layer m (by omega : i ≤ q+1)).mp close)
    exact ⟨iff_of_false u.1 v.1, iff_of_false u.2 v.2⟩
  by_cases e : G.edge x z
  · by_cases locked : G.near (i+1) x
    · have a : V.iso x x' := h.resolve_right (fun b => b.1 locked)
      have n : G.near (i+2) z := Or.inr ⟨x, G.sym e, locked⟩
      obtain ⟨z', m⟩ := V.left (G.larger (by omega : i+2 ≤ q+1) n)
      exact ⟨z', Or.inl m, V.pair a m⟩
    have b : ¬ H.near (i+1) x' := by
      rcases h with h | ⟨_,b,_⟩
      · exact fun v => locked ((V.layer h (by omega : i+1 ≤ q+1)).mpr v)
      exact b
    have pos : G.pos x ↔ H.pos x' := h.elim V.status (fun a => a.2.2)
    obtain ⟨z', e'⟩ := pos.mp ⟨z, e⟩
    have f : ¬ H.near i z' := fun n => b (Or.inr ⟨z', e', n⟩)
    have l : V.link i z z' :=
      Or.inr ⟨close, f, iff_of_true ⟨x, G.sym e⟩ ⟨x', H.sym e'⟩⟩
    have ne : x' ≠ z' := by
      intro bad
      subst z'
      exact H.ir e'
    exact ⟨z', l, iff_of_false same ne, iff_of_true e e'⟩
  by_cases pos : G.pos z
  · obtain ⟨z', p, f, ne, d⟩ := V.live.useFar (by omega : i ≤ q) close pos x'
    exact ⟨z', Or.inr ⟨close, f, iff_of_true pos p⟩, iff_of_false same ne, iff_of_false e d⟩
  obtain ⟨z', p, f, ne, d⟩ := V.dead.useFar (by omega : i ≤ q) close pos x'
  exact ⟨z', Or.inr ⟨close, f, iff_of_false pos p⟩, iff_of_false same ne, iff_of_false e d⟩

def pairAt (W : View G H q) (j : Nat) (a b : A) (c d : B) :=
  W.link j a c ∧ W.link j b d ∧ (a = b ↔ c = d) ∧ (G.edge a b ↔ H.edge c d)

theorem swap (h : V.pairAt i x y x' y') : V.pairAt i y x y' x' := by
  exact ⟨h.2.1, h.1, ⟨fun t => (h.2.2.1.mp t.symm).symm, fun t => (h.2.2.1.mpr t.symm).symm⟩,
    ⟨fun e => H.sym (h.2.2.2.mp (G.sym e)), fun e => G.sym (h.2.2.2.mpr (H.sym e))⟩⟩

end View

/-- Read a flag at the left name and bind the right name. Exchange permits
    both operations in the other coordinate. Diagonal atoms are constants. -/
inductive Formula (J : Type) where
  | flag (j : J)
  | eq
  | adj
  | neg (f : Formula J)
  | both (f g : Formula J)
  | exchange (f : Formula J)
  | someRight (f : Formula J)

namespace Formula

def depth : Formula J → Nat
  | flag _ | eq | adj => 0
  | neg f | exchange f => depth f
  | both f g => max (depth f) (depth g)
  | someRight f => depth f + 1

def holds (G : Graph A J) : Formula J → A → A → Prop
  | flag j, x, _ => G.flag j x
  | eq, x, y => x = y
  | adj, x, y => G.edge x y
  | neg f, x, y => ¬ holds G f x y
  | both f g, x, y => holds G f x y ∧ holds G g x y
  | exchange f, x, y => holds G f y x
  | someRight f, x, _ => ∃ z, holds G f x z

theorem agree (V : View G H q) (f : Formula J) {i : Nat} {x y : A} {x' y' : B}
    (rank : depth f ≤ i) (cap : i ≤ q) (h : V.pairAt i x y x' y') :
    holds G f x y ↔ holds H f x' y' := by
  induction f generalizing i x y x' y' with
  | flag j => exact View.flags h.1 j
  | eq => exact h.2.2.1
  | adj => exact h.2.2.2
  | neg f ih => exact not_congr (ih rank cap h)
  | both f g ih jh =>
    rw [depth, Nat.max_le] at rank
    exact and_congr (ih rank.1 cap h) (jh rank.2 cap h)
  | exchange f ih => exact ih rank cap (View.swap h)
  | someRight f ih =>
    rw [depth] at rank
    cases i with
    | zero => omega
    | succ t =>
      simp only [holds]
      constructor
      · rintro ⟨z, ok⟩
        obtain ⟨w, link, same, adj⟩ := View.move cap h.1 z
        have p : V.pairAt t x z x' w := ⟨View.relax h.1, link, same, adj⟩
        exact ⟨w, (ih (by omega) (by omega) p).mp ok⟩
      · rintro ⟨w, ok⟩
        obtain ⟨z, link, same, adj⟩ := View.move cap (View.reverse h.1) w
        have p : V.pairAt t x z x' w :=
          ⟨View.relax h.1, View.backLink link, same.symm, adj.symm⟩
        exact ⟨z, (ih (by omega) (by omega) p).mpr ok⟩

theorem atCenter (V : View G H q) (f : Formula J) (rank : depth f ≤ q)
    {x : A} (h : G.center x) :
    ∃ y, V.iso x y ∧ (holds G f x x ↔ holds H f y y) := by
  obtain ⟨y, a⟩ := V.left (G.larger (Nat.zero_le (q+1)) h)
  exact ⟨y, a, agree V f rank (Nat.le_refl q) ⟨Or.inl a, Or.inl a, V.pair a a⟩⟩

end Formula

#print axioms View.move
#print axioms Formula.agree
#print axioms Formula.atCenter

end Degree
