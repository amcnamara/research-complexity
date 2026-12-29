import Std

/-!
Graphs are relations after mutuality. No connectedness, finiteness or
restriction on loops is needed for this part of the encoding.
-/
namespace Parallel

structure Graph (V : Type) where
  root : V
  edge : V → V → Prop
  next_unique : ∀ {x y z}, edge x y → edge x z → y = z
  prev_unique : ∀ {x y z}, edge y x → edge z x → y = z
  starts : ∃ y, edge root y
  noPrev : ¬ ∃ y, edge y root

namespace Graph
variable {V W : Type} (g : Graph V) (h : Graph W)

def incoming (x : V) : Prop := ∃ y, g.edge y x
def outgoing (x : V) : Prop := ∃ y, g.edge x y
def plus (x : V) : Prop := g.incoming x ∧ ¬ g.outgoing x
def minus (x : V) : Prop := x ≠ g.root ∧ g.outgoing x ∧ ¬ g.incoming x

theorem rootIn : ¬ g.incoming g.root := g.noPrev
theorem rootOut : g.outgoing g.root := g.starts

open Classical in
noncomputable def weight (x : V) : Int :=
  if g.plus x then 1 else if g.minus x then -1 else 0

def attach (x y : V × W) : Prop :=
  (x.2 = h.root ∧ y.2 = h.root ∧ g.edge x.1 y.1) ∨
  (x.1 = y.1 ∧ ((g.plus x.1 ∧ h.edge x.2 y.2) ∨
                 (g.minus x.1 ∧ h.edge y.2 x.2)))

theorem out_conflict {x y : V × W} (z : x.2 = h.root) (a : g.outgoing x.1)
    (b : (g.plus x.1 ∧ h.edge x.2 y.2) ∨ (g.minus x.1 ∧ h.edge y.2 x.2)) :
    False := by
  rcases b with ⟨p, _⟩ | ⟨_, e⟩
  · exact p.2 a
  · exact h.noPrev ⟨_, z ▸ e⟩

theorem in_conflict {x y : V × W} (z : x.2 = h.root) (a : g.incoming x.1)
    (b : (g.plus x.1 ∧ h.edge y.2 x.2) ∨ (g.minus x.1 ∧ h.edge x.2 y.2)) :
    False := by
  rcases b with ⟨_, e⟩ | ⟨m, _⟩
  · exact h.noPrev ⟨_, z ▸ e⟩
  · exact m.2.2 a

theorem next {x y z : V × W} (a : g.attach h x y) (b : g.attach h x z) : y = z := by
  rcases a with ⟨hx, hy, e⟩ | ⟨xy, v⟩ <;> rcases b with ⟨hx', hz, f⟩ | ⟨xz, w⟩
  · exact Prod.ext (g.next_unique e f) (hy.trans hz.symm)
  · exact False.elim (g.out_conflict h (x:=x) (y:=z) hx ⟨_, e⟩ w)
  · exact False.elim (g.out_conflict h (x:=x) (y:=y) hx' ⟨_, f⟩ v)
  · apply Prod.ext (xy.symm.trans xz)
    rcases v with ⟨p,e⟩ | ⟨m,e⟩ <;> rcases w with ⟨p',f⟩ | ⟨m',f⟩
    · exact h.next_unique e f
    · exact False.elim (p.2 m'.2.1)
    · exact False.elim (p'.2 m.2.1)
    · exact h.prev_unique e f

theorem prev {x y z : V × W} (a : g.attach h y x) (b : g.attach h z x) : y = z := by
  rcases a with ⟨hy, hx, e⟩ | ⟨yx, v⟩ <;> rcases b with ⟨hz, hx', f⟩ | ⟨zx, w⟩
  · exact Prod.ext (g.prev_unique e f) (hy.trans hz.symm)
  · rw [zx] at w
    exact False.elim (g.in_conflict h (x:=x) (y:=z) hx ⟨_, e⟩ w)
  · rw [yx] at v
    exact False.elim (g.in_conflict h (x:=x) (y:=y) hx' ⟨_, f⟩ v)
  · apply Prod.ext (yx.trans zx.symm)
    rw [yx] at v
    rw [zx] at w
    rcases v with ⟨p,e⟩ | ⟨m,e⟩ <;> rcases w with ⟨p',f⟩ | ⟨m',f⟩
    · exact h.prev_unique e f
    · exact False.elim (p.2 m'.2.1)
    · exact False.elim (p'.2 m.2.1)
    · exact h.next_unique e f

def product : Graph (V × W) where
  root := (g.root, h.root)
  edge := g.attach h
  next_unique := g.next h
  prev_unique := g.prev h
  starts := by
    obtain ⟨y, e⟩ := g.starts
    exact ⟨(y, h.root), Or.inl ⟨rfl, rfl, e⟩⟩
  noPrev := by
    rintro ⟨y, (⟨_, _, e⟩ | ⟨hy, (⟨p,_⟩ | ⟨m,_⟩)⟩)⟩
    · exact g.noPrev ⟨_, e⟩
    · rw [hy] at p
      exact g.rootIn p.1
    · exact m.1 hy

theorem out_pair (x : V) (y : W) :
    (g.product h).outgoing (x,y) ↔
      (y = h.root ∧ g.outgoing x) ∨ (g.plus x ∧ h.outgoing y) ∨
        (g.minus x ∧ h.incoming y) := by
  constructor
  · rintro ⟨⟨u,v⟩, (⟨r, _, e⟩ | ⟨_, (⟨p,e⟩ | ⟨m,e⟩)⟩)⟩
    · exact .inl ⟨r, u, e⟩
    · exact .inr (.inl ⟨p, v, e⟩)
    · exact .inr (.inr ⟨m, v, e⟩)
  · rintro (⟨r, u, e⟩ | ⟨p, v, e⟩ | ⟨m, v, e⟩)
    · exact ⟨(u, h.root), .inl ⟨r, rfl, e⟩⟩
    · exact ⟨(x, v), .inr ⟨rfl, .inl ⟨p, e⟩⟩⟩
    · exact ⟨(x, v), .inr ⟨rfl, .inr ⟨m, e⟩⟩⟩

theorem in_pair (x : V) (y : W) :
    (g.product h).incoming (x,y) ↔
      (y = h.root ∧ g.incoming x) ∨ (g.plus x ∧ h.incoming y) ∨
        (g.minus x ∧ h.outgoing y) := by
  constructor
  · rintro ⟨⟨u,v⟩, (⟨_, r, e⟩ | ⟨eq, (⟨p,e⟩ | ⟨m,e⟩)⟩)⟩
    · exact .inl ⟨r, u, e⟩
    · rw [eq] at p
      exact .inr (.inl ⟨p, v, e⟩)
    · rw [eq] at m
      exact .inr (.inr ⟨m, v, e⟩)
  · rintro (⟨r, u, e⟩ | ⟨p, v, e⟩ | ⟨m, v, e⟩)
    · exact ⟨(u, h.root), .inl ⟨rfl, r, e⟩⟩
    · exact ⟨(x, v), .inr ⟨rfl, .inl ⟨p, e⟩⟩⟩
    · exact ⟨(x, v), .inr ⟨rfl, .inr ⟨m, e⟩⟩⟩

theorem product_weight (x : V) (y : W) :
    (g.product h).weight (x,y) = g.weight x * h.weight y := by
  have base : (g.product h).root = (g.root, h.root) := rfl
  by_cases hx : x = g.root
  · subst x
    simp [weight, plus, minus, in_pair, out_pair, base, g.rootIn, g.rootOut]
  by_cases hy : y = h.root
  · subst y
    by_cases i : g.incoming x <;> by_cases o : g.outgoing x <;>
      simp [weight, plus, minus, in_pair, out_pair, base, hx, i, o, h.rootIn, h.rootOut]
  by_cases i : g.incoming x <;> by_cases o : g.outgoing x <;>
    by_cases j : h.incoming y <;> by_cases p : h.outgoing y <;>
    simp [weight, plus, minus, in_pair, out_pair, base, hx, hy, i, o, j, p]

end Graph

-- A nonempty, arbitrarily long list with heterogeneous vertex types.
inductive Chain : Type → Type 1 where
  | last {V : Type} (g : Graph V) : Chain V
  | cons {V W : Type} (g : Graph V) (tail : Chain W) : Chain (V × W)

namespace Chain

def graph {V : Type} : Chain V → Graph V
  | last g => g
  | cons g tail => g.product tail.graph

noncomputable def signedTuple {V : Type} : Chain V → V → Int
  | last g, x => g.weight x
  | cons g tail, (x,y) => g.weight x * tail.signedTuple y

theorem weight {V : Type} (gs : Chain V) (x : V) : gs.graph.weight x = gs.signedTuple x := by
  induction gs with
  | last => rfl
  | cons g tail ih =>
    rcases x with ⟨x,y⟩
    exact (g.product_weight tail.graph x y).trans (congrArg (g.weight x * ·) (ih y))

end Chain

#print axioms Graph.product
#print axioms Graph.product_weight
#print axioms Chain.weight
end Parallel
