import Std

namespace BipartiteOverlap

variable {V C : Type} {E : V → V → Prop} {hub : V → Prop} {k : Nat}

-- The common-neighbor test for lying on a four-cycle in a simple graph.
def quad (E : V → V → Prop) (x : V) :=
  ∃ a b y, E x a ∧ E x b ∧ a ≠ b ∧ y ≠ x ∧ E a y ∧ E b y

def liveEdge (E : V → V → Prop) (x y : V) := E x y ∧ ¬quad E x ∧ ¬quad E y

-- A route to a survivor through a deleted region.
inductive Exit (E : V → V → Prop) : V → V → Prop where
  | atSite {x} : ¬quad E x → Exit E x x
  | step {x y z} : quad E x → E x y → Exit E y z → Exit E x z

theorem follow {x z : V} {P : V → Prop} (p : Exit E x z)
    (closed : ∀ x y, P x → quad E x → E x y → P y) (hx : P x) :
    P z ∧ ¬quad E z := by
  induction p with
  | atSite live => exact ⟨hx, live⟩
  | step dead e _ ih => exact ih (closed _ _ hx dead e)

inductive Walk (E : V → V → Prop) : V → Nat → V → Prop where
  | stay (x) : Walk E x 0 x
  | step {x y z n} : E x y → Walk E y n z → Walk E x (n+1) z

-- A full joined connection, starting at the checked hub. The opposite
-- endpoint need not be known to be a hub in the residual graph.
structure Line (R : V → V → Prop) (hub : V → Prop) (k : Nat) where
  pos : Nat → V
  start : hub (pos 0)
  plain : ∀ i, 0 < i → i < 4*k+1 → ¬hub (pos i)
  back : ∀ i, 0 < i → i < 4*k+1 → R (pos i) (pos (i-1))
  only : ∀ i y, 0 < i → i < 4*k+1 → R (pos i) y →
    y = pos (i-1) ∨ y = pos (i+1)

variable {R : V → V → Prop}

theorem reach (l : Line R hub k) {i : Nat} (hi : i ≤ 2*k) :
    Walk R (l.pos i) i (l.pos 0) := by
  induction i with
  | zero => exact .stay _
  | succ i ih => exact .step (l.back (i+1) (by omega) (by omega)) (ih (by omega))

theorem force (l : Line R hub k) {x z : V} {n : Nat}
    (p : Walk R x n z) (hz : hub z) :
    ∀ i, x = l.pos i → n ≤ i → i+n < 4*k+1 → z = l.pos 0 := by
  induction p with
  | stay x =>
    intro i eq _ h
    subst x
    by_cases zero : i = 0
    · rw [zero]
    · exact False.elim (l.plain i (by omega) (by omega) hz)
  | @step x y z n e _ ih =>
    intro i eq left right
    subst x
    rcases l.only i y (by omega) (by omega) e with h | h
    · exact ih hz (i-1) h (by omega) (by omega)
    · exact ih hz (i+1) h (by omega) (by omega)

theorem common (l r : Line R hub k) {i j : Nat}
    (hi : i ≤ 2*k) (hj : j ≤ 2*k) (eq : l.pos i = r.pos j) :
    l.pos 0 = r.pos 0 := by
  rcases Nat.le_total i j with le | le
  · exact force r (reach l hi) l.start j eq le (by omega)
  · exact (force l (reach r hj) r.start i eq.symm le (by omega)).symm

-- Inputs are local consequences of checking a cell. A live hub uses
-- index zero on one of its connections. At a live site take its own arm.
structure Certificates (E : V → V → Prop) (hub : V → Prop)
    (k : Nat) (member : C → V → Prop) : Prop where
  route : ∀ c x, member c x → ∃ y, Exit E x y
  closed : ∀ c x y, member c x → quad E x → E x y → member c y
  line : ∀ c y, member c y → ¬quad E y →
    ∃ l : Line (liveEdge E) hub k, member c (l.pos 0) ∧ ∃ i, i ≤ 2*k ∧ y = l.pos i
  named : ∀ c d a, hub a → member c a → member d a → c = d

theorem disjoint {member : C → V → Prop} (s : Certificates E hub k member)
    {c d : C} {x : V} (hc : member c x) (hd : member d x) : c = d := by
  obtain ⟨y, p⟩ := s.route c x hc
  obtain ⟨m, live⟩ := follow p (s.closed c) hc
  obtain ⟨n, _⟩ := follow p (s.closed d) hd
  obtain ⟨l, a, i, left, x1⟩ := s.line c y m live
  obtain ⟨r, b, j, right, x2⟩ := s.line d y n live
  have eq := common l r left right (x1.symm.trans x2)
  rw [← eq] at b
  exact s.named c d _ l.start a b

#print axioms follow
#print axioms reach
#print axioms force
#print axioms common
#print axioms disjoint
end BipartiteOverlap
