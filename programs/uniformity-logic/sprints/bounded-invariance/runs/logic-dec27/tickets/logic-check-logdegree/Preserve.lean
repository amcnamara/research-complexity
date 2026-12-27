import Std

/-!
Two undirected simple graphs on the same vertices have the same isolates.
For one distinguished vertex they agree at all points up to radius q.
A fresh non-neighbor outside the smaller balls exists on both sides.
The conclusion covers the full two-name syntax, including shadowing.
-/
namespace Preserve

variable {X : Type}

structure Graph (X : Type) where
  edge : X → X → Prop
  symm : ∀ {x y}, edge x y → edge y x
  simple : ∀ x, ¬ edge x x

structure View (X : Type) where
  root : X
  live : X → Prop
  near : Nat → X → Prop
  atRoot : ∀ i, near i root
  mono : ∀ i x, near i x → near (i+1) x

variable {G H : Graph X} {R : View X} {q : Nat}

def Far (R : View X) (i : Nat) (x : X) := R.live x ∧ ¬ R.near i x
def Mate (R : View X) (i : Nat) (x y : X) := x = y ∨ (Far R i x ∧ Far R i y)

structure Space (R : View X) (q : Nat) (G : Graph X) : Prop where
  alive : ∀ x, R.live x ↔ ∃ y, G.edge x y
  reach : ∀ i, i < q → ∀ x y, R.near i x → G.edge x y → R.near (i+1) y
  spare : ∀ i, i < q → ∀ x, ∃ z, Far R i z ∧ x ≠ z ∧ ¬ G.edge x z

structure Change (R : View X) (q : Nat) (G H : Graph X) : Prop where
  old : Space R q G
  new : Space R q H
  same : ∀ i, i ≤ q → ∀ x, R.near i x → ∀ y, G.edge x y ↔ H.edge x y

theorem Change.reverse (h : Change R q G H) : Change R q H G :=
  ⟨h.new, h.old, fun i hi x hx y => (h.same i hi x hx y).symm⟩

variable {i : Nat} {x x' y : X}

theorem Far.down (f : Far R (i+1) x) : Far R i x :=
  ⟨f.1, fun h => f.2 (R.mono i x h)⟩

theorem Mate.down (m : Mate R (i+1) x x') : Mate R i x x' :=
  m.imp_right fun h => ⟨h.1.down, h.2.down⟩

theorem Mate.flag (m : Mate R i x x') : x = R.root ↔ x' = R.root := by
  rcases m with rfl | ⟨f, g⟩
  · rfl
  · exact ⟨fun e => (f.2 (e.symm ▸ R.atRoot i)).elim,
      fun e => (g.2 (e.symm ▸ R.atRoot i)).elim⟩

theorem Space.neighbor (s : Space R q G) (hi : i < q)
    (f : Far R (i+1) x) (e : G.edge x y) : Far R i y :=
  ⟨(s.alive y).mpr ⟨x, G.symm e⟩, fun n => f.2 (s.reach i hi y x n (G.symm e))⟩

theorem Change.play (h : Change R q G H) (hi : i < q)
    (m : Mate R (i+1) x x') (y : X) :
    ∃ y', Mate R i y y' ∧ (x = y ↔ x' = y') ∧ (G.edge x y ↔ H.edge x' y') := by
  by_cases same : x = y
  · subst y
    exact ⟨x', m.down, iff_of_true rfl rfl, iff_of_false (G.simple x) (H.simple x')⟩
  by_cases far : Far R (i+1) x
  · have far' : Far R (i+1) x' := m.elim (fun e => e ▸ far) fun p => p.2
    by_cases edge : G.edge x y
    · obtain ⟨z, ez⟩ := (h.new.alive x').mp far'.1
      exact ⟨z, .inr ⟨h.old.neighbor hi far edge, h.new.neighbor hi far' ez⟩,
        iff_of_false same (fun e => H.simple z (e ▸ ez)), iff_of_true edge ez⟩
    by_cases fy : Far R i y
    · obtain ⟨z, fz, ne, no⟩ := h.new.spare i hi x'
      exact ⟨z, .inr ⟨fy, fz⟩, iff_of_false same ne, iff_of_false edge no⟩
    exact ⟨y, .inl rfl, iff_of_false same (fun e => fy (e ▸ far'.down)),
      iff_of_false edge (fun e => fy (h.new.neighbor hi far' e))⟩
  · have eq : x = x' := m.resolve_right (fun a => far a.1)
    subst x'
    refine ⟨y, .inl rfl, Iff.rfl, ?_⟩
    by_cases near : R.near (i+1) x
    · exact h.same _ hi x near y
    · have dead : ¬ R.live x := fun l => far ⟨l, near⟩
      exact iff_of_false (fun e => dead ((h.old.alive x).mpr ⟨y, e⟩))
        (fun e => dead ((h.new.alive x).mpr ⟨y, e⟩))

abbrev Env (X : Type) := Bool → X
def put (z : Env X) (b : Bool) (x : X) : Env X := fun c => if c = b then x else z c

structure Pair (R : View X) (i : Nat) (G H : Graph X) (z z' : Env X) : Prop where
  rel : ∀ b, Mate R i (z b) (z' b)
  eqv : z false = z true ↔ z' false = z' true
  adj : G.edge (z false) (z true) ↔ H.edge (z' false) (z' true)

variable {z z' : Env X}

theorem Pair.flip (s : Pair R i G H z z') : Pair R i H G z' z := by
  refine ⟨fun b => ?_, s.eqv.symm, s.adj.symm⟩
  rcases s.rel b with e | f
  · exact .inl e.symm
  · exact .inr f.symm

theorem Pair.move (h : Change R q G H) (hi : i < q)
    (s : Pair R (i+1) G H z z') (b : Bool) (y : X) :
    ∃ y', Pair R i G H (put z b y) (put z' b y') := by
  cases b with
  | true =>
    obtain ⟨v, m, eq, adj⟩ := h.play hi (s.rel false) y
    exact ⟨v, (fun | false => (s.rel false).down | true => m), eq, adj⟩
  | false =>
    obtain ⟨v, m, eq, adj⟩ := h.play hi (s.rel true) y
    refine ⟨v, (fun | false => m | true => (s.rel true).down), ?_, ?_⟩
    · exact ⟨fun e => (eq.mp e.symm).symm, fun e => (eq.mpr e.symm).symm⟩
    · exact ⟨fun e => H.symm (adj.mp (G.symm e)), fun e => G.symm (adj.mpr (H.symm e))⟩

inductive Form where
  | flag (b : Bool)
  | eq (b c : Bool)
  | edge (b c : Bool)
  | neg (p : Form)
  | conj (p r : Form)
  | ex (b : Bool) (p : Form)

def rank : Form → Nat
  | .flag _ | .eq _ _ | .edge _ _ => 0
  | .neg p => rank p
  | .conj p r => max (rank p) (rank r)
  | .ex _ p => rank p + 1

def holds (G : Graph X) (root : X) : Form → Env X → Prop
  | .flag b, e => e b = root
  | .eq b c, e => e b = e c
  | .edge b c, e => G.edge (e b) (e c)
  | .neg p, e => ¬ holds G root p e
  | .conj p r, e => holds G root p e ∧ holds G root r e
  | .ex b p, e => ∃ y, holds G root p (put e b y)

theorem compare (h : Change R q G H) (p : Form) (lo : rank p ≤ i) (hi : i ≤ q)
    (s : Pair R i G H z z') : holds G R.root p z ↔ holds H R.root p z' := by
  induction p generalizing i z z' with
  | flag b => exact (s.rel b).flag
  | eq b c =>
    cases b <;> cases c
    · exact iff_of_true rfl rfl
    · exact s.eqv
    · exact ⟨fun e => (s.eqv.mp e.symm).symm, fun e => (s.eqv.mpr e.symm).symm⟩
    · exact iff_of_true rfl rfl
  | edge b c =>
    cases b <;> cases c
    · exact iff_of_false (G.simple _) (H.simple _)
    · exact s.adj
    · exact ⟨fun e => H.symm (s.adj.mp (G.symm e)), fun e => G.symm (s.adj.mpr (H.symm e))⟩
    · exact iff_of_false (G.simple _) (H.simple _)
  | neg p ih => exact not_congr (ih lo hi s)
  | conj p r l u =>
    rw [rank] at lo
    exact and_congr (l (by omega) hi s) (u (by omega) hi s)
  | ex b p ih =>
    rw [rank] at lo
    cases i with
    | zero => omega
    | succ i =>
      constructor
      · rintro ⟨y, hy⟩
        obtain ⟨v, m⟩ := s.move h hi b y
        exact ⟨v, (ih (by omega) (by omega) m).mp hy⟩
      · rintro ⟨v, hv⟩
        obtain ⟨y, m⟩ := s.flip.move h.reverse hi b v
        exact ⟨y, (ih (by omega) (by omega) m.flip).mpr hv⟩

theorem root (h : Change R q G H) (p : Form) (le : rank p ≤ q) :
    holds G R.root p (fun _ => R.root) ↔ holds H R.root p (fun _ => R.root) :=
  compare h p le (Nat.le_refl q)
    ⟨fun _ => .inl rfl, Iff.rfl, iff_of_false (G.simple _) (H.simple _)⟩

#print axioms Change.play
#print axioms Pair.move
#print axioms compare
#print axioms root
end Preserve
