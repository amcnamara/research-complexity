import Bounds

/-! Acyclic realization with exactly one gate per distinct rooted subtree.
Both successors may point to the same gate. -/
namespace Threshold
open Tree Finset
open scoped Classical
noncomputable section

structure Graph (G : Type) where
  root : G
  gate : G → Bool ⊕ (Wire × (Bool → G))
  height : G → ℕ
  desc : ∀ g w f, gate g = .inr (w,f) → ∀ b, height (f b) < height g

namespace Graph
variable {G : Type} (P : Graph G)

def expand (g : G) : Tree :=
  match _h : P.gate g with
  | .inl b => done b
  | .inr (w,f) => ask w fun b => expand (f b)
termination_by P.height g
decreasing_by exact P.desc g _ _ _h _

def legal (n h : ℕ) := ∀ g w f, P.gate g = .inr (w,f) → w.valid n h

def execute (y : Input) := (P.expand P.root).run y
end Graph

namespace Tree

lemma nested {u t : Tree} (h : u ∈ t.nodes) : u.nodes ⊆ t.nodes := by
  induction t with
  | done b => simp [nodes] at h; subst u; exact Subset.rfl
  | ask w f ih =>
    rw [nodes,mem_insert,mem_union] at h
    rcases h with rfl|l|r
    · exact Subset.rfl
    · exact (ih false l).trans (child_mem _ _ _)
    exact (ih true r).trans (child_mem _ _ _)

lemma sub_valid {u t : Tree} {n h : ℕ} (hv : t.valid n h) (mem : u ∈ t.nodes) :
    u.valid n h := by
  induction t with
  | done b => simp [nodes] at mem; exact mem.symm ▸ hv
  | ask w f ih =>
    rw [nodes,mem_insert,mem_union] at mem
    rcases mem with rfl|l|r
    · exact hv
    · rw [valid] at hv
      exact ih false (hv.2 false) l
    rw [valid] at hv
    exact ih true (hv.2 true) r

abbrev Gate (t : Tree) := { u : Tree // u ∈ t.nodes }

def step (t u : Tree) (h : u ∈ t.nodes) : Bool ⊕ (Wire × (Bool → t.Gate)) :=
  match u with
  | done b => .inl b
  | ask w f => .inr (w,fun b => ⟨f b,nested h (child_mem w f b (self_mem _))⟩)

def realize (t : Tree) : Graph t.Gate where
  root := ⟨t,self_mem t⟩
  gate g := step t g.val g.property
  height g := g.val.height
  desc := by
    rintro ⟨u,h⟩ w f e b
    cases u with
    | done => contradiction
    | ask z g =>
      change step t (ask z g) h = _ at e
      rw [step] at e
      cases e
      exact acyclic w g b

lemma realize_legal {t : Tree} {n h : ℕ} (hv : t.valid n h) : t.realize.legal n h := by
  rintro ⟨u,hg⟩ w f e
  have validGate := sub_valid hv hg
  cases u with
  | done => contradiction
  | ask z g =>
    change step t (ask z g) hg = _ at e
    rw [step] at e
    cases e
    rw [valid] at validGate
    exact validGate.1

theorem unfold_gate (t u : Tree) (mem : u ∈ t.nodes) :
    t.realize.expand ⟨u,mem⟩ = u := by
  induction u with
  | done b => rw [Graph.expand]; rfl
  | ask w f ih =>
    rw [Graph.expand]
    change ask w (fun b => t.realize.expand ⟨f b,nested mem (child_mem w f b (self_mem _))⟩) =
      ask w f
    exact congrArg (ask w) (funext fun b => ih b _)

theorem execute (t : Tree) (y : Input) : t.realize.execute y = t.run y := by
  change (t.realize.expand ⟨t,self_mem t⟩).run y = _
  rw [unfold_gate]

#print axioms execute
end Tree
end
end Threshold
