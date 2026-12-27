import Mathlib.Data.Finset.Max
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Group.Basic

/- A total-placement strategy and a directional search protocol are
   different objects. Transfer the former to the latter with explicit
   rectangle and leaf-count semantics. -/
namespace SharingCheck
open Finset

variable {V X Y : Type} [DecidableEq V]

/-- M is the set already marked. A new challenge can stay at the old
    vertex or move to a just announced mark. The budget counts placements. -/
inductive Win (edge : V → V → Prop) : Finset V → V → ℕ → Prop where
  | stop {M v b} (done : ∀ u, edge u v → u ∈ M) : Win edge M v b
  | step {M v b} (S : Finset V)
      (next : ∀ w, w = v ∨ w ∈ S → Win edge (M ∪ S) w b) :
      Win edge M v (S.card + b)

/-- Each round splits a rectangle into a grid of disjoint fibers of two
    local messages. Empty fibers can be retained. The index is an upper
    bound on the total number of leaves, including all repetitions. -/
inductive Grid (valid : V → X → Y → Prop) : (X → Prop) → (Y → Prop) → ℕ → Prop where
  | leaf {A B n} (w : V) (pos : 1 ≤ n)
      (correct : ∀ x y, A x → B y → valid w x y) : Grid valid A B n
  | round {A B n} {L : Type} [Fintype L] (left : X → L) (right : Y → L)
      (children : ∀ i j : L,
        Grid valid (fun x => A x ∧ left x = i) (fun y => B y ∧ right y = j) n) :
      Grid valid A B ((Fintype.card L)^2 * n)

def diff (a : X → V → Bool) (b : Y → V → Bool) (v : V) (x : X) (y : Y) : Prop :=
  a x v = true ∧ b y v = false

def first (rank : V → ℕ) (a : X → V → Bool) (b : Y → V → Bool)
    (M : Finset V) (v : V) (x : X) (y : Y) : Prop :=
  diff a b v x y ∧ ∀ u ∈ M, diff a b u x y → rank v ≤ rank u

def target (edge : V → V → Prop) (a : X → V → Bool) (b : Y → V → Bool)
    (v : V) (x : X) (y : Y) : Prop :=
  diff a b v x y ∧ ∀ u, ¬ edge u v

/-- This is the only gate property required by the game. -/
theorem binary (op : Bool → Bool → Bool)
    (mono : ∀ a b c d, a ≤ c → b ≤ d → op a b ≤ op c d)
    (u v w z : Bool) (h : op u v = true ∧ op w z = false) :
    (u = true ∧ w = false) ∨ (v = true ∧ z = false) := by
  by_contra no
  have p : u ≤ w := by cases u <;> cases w <;> simp_all
  have q : v ≤ z := by cases v <;> cases z <;> simp_all
  have := mono u v w z p q
  rw [h.1,h.2] at this
  exact (by decide : ¬ (true ≤ false)) this

theorem simulate (edge : V → V → Prop) (rank : V → ℕ)
    (a : X → V → Bool) (b : Y → V → Bool)
    (topo : ∀ u v, edge u v → rank u < rank v)
    (down : ∀ x y v, diff a b v x y → (∃ u, edge u v) →
        ∃ u, edge u v ∧ diff a b u x y)
    {M : Finset V} {v : V} {n : ℕ} (win : Win edge M v n)
    (A : X → Prop) (B : Y → Prop)
    (inv : ∀ x y, A x → B y → first rank a b M v x y) :
    Grid (target edge a b) A B (4^n) := by
  classical
  induction win generalizing A B with
  | @stop M v n done =>
    refine .leaf v (by exact Nat.one_le_pow _ _ (by decide)) ?_
    intro x y hx hy
    obtain ⟨dv,least⟩ := inv x y hx hy
    refine ⟨dv, ?_⟩
    intro u hu
    obtain ⟨t,ht,dt⟩ := down x y v dv ⟨u,hu⟩
    exact (not_le.mpr (topo t v ht)) (least t (done t ht) dt)
  | @step M v n S next ih =>
    let left : X → (S → Bool) := fun x i => a x i
    let right : Y → (S → Bool) := fun y i => b y i
    have cost : 4^(S.card+n) = Fintype.card (S → Bool)^2 * 4^n := by
      rw [pow_add, Fintype.card_fun, Fintype.card_bool, Fintype.card_coe, pow_right_comm]
      rfl
    rw [cost]
    apply Grid.round left right
    intro i j
    let fresh := S.attach.filter (fun u => i u = true ∧ j u = false)
    let possible := insert v (fresh.image Subtype.val)
    obtain ⟨w,hw,minimal⟩ := exists_min_image possible rank ⟨v, mem_insert_self _ _⟩
    have legal : w = v ∨ w ∈ S := by
      rcases mem_insert.mp hw with h | h
      · exact Or.inl h
      · obtain ⟨u,_,rfl⟩ := mem_image.mp h
        exact Or.inr u.property
    apply ih w legal
    rintro x y ⟨hx,xi⟩ ⟨hy,yj⟩
    obtain ⟨dv,least⟩ := inv x y hx hy
    have selected (u : S) : u ∈ fresh ↔ diff a b u x y := by
      simp only [fresh,mem_filter,mem_attach,true_and,← xi,← yj,left,right,diff]
    constructor
    · rcases mem_insert.mp hw with h | h
      · exact h.symm ▸ dv
      · obtain ⟨u,hu,rfl⟩ := mem_image.mp h
        exact (selected u).mp hu
    · intro u hu du
      rcases mem_union.mp hu with old | new
      · exact (minimal v (mem_insert_self _ _)).trans (least u old du)
      · apply minimal u
        exact mem_insert_of_mem (mem_image.mpr ⟨⟨u,new⟩,(selected ⟨u,new⟩).mpr du,rfl⟩)

#print axioms SharingCheck.binary
#print axioms SharingCheck.simulate
end SharingCheck
