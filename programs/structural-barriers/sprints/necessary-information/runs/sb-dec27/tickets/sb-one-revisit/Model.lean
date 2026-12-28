import Stretch

/-! Unfolded gates. Give one continuation tree per physical gate.
Every residual reached by an assignment must be present, including leaves.
Several gates may unfold to the same tree. -/
namespace Revisit
open Tree Finset
open scoped Classical
noncomputable section

structure Model (A I G : Type) [Fintype A] [DecidableEq A] [Fintype I] [DecidableEq I] where
  top : Tree (A ⊕ I) Bool
  suffix : G → Tree (A ⊕ I) Bool
  address : I → A → Bool
  closed : ∀ y p u, Reaches y top p u → ∃ g, suffix g = u
  legal : Legal top (Sum.inr : I → A ⊕ I)
  correct : ∀ i x, top.result (diag address i x) = x i

namespace Model
variable {A I G : Type} [Fintype A] [DecidableEq A] [Fintype I] [DecidableEq I]
  (M : Model A I G)

def seen (u : Tree (A ⊕ I) Bool) (R : Finset I) :=
  ∃ y, occurs M.top u R y

abbrev Record := { z : G × Finset I // M.seen (M.suffix z.1) z.2 }

def gate (r : M.Record) := r.val.1
def past (r : M.Record) := r.val.2
def rest (r : M.Record) := M.suffix (M.gate r)

variable {u : Tree (A ⊕ I) Bool} {R : Finset I}

lemma available (h : M.seen u R) : ∃ g, M.suffix g = u := by
  obtain ⟨y,p,hit,_⟩ := h
  exact M.closed y p u hit

def put (h : M.seen u R) : M.Record :=
  ⟨((M.available h).choose,R),by
    change M.seen (M.suffix (M.available h).choose) R
    rw [(M.available h).choose_spec]
    exact h⟩

lemma put_rest (h : M.seen u R) : M.rest (M.put h) = u :=
  (M.available h).choose_spec

lemma put_past (h : M.seen u R) : M.past (M.put h) = R := rfl

def visits (r : M.Record) (x : Table I) (i : I) :=
  occurs M.top (M.rest r) (M.past r) (diag M.address i x)

def endSet (r : M.Record) (x : Table I) :=
  M.past r ∪ ((M.rest r).chunk x).toFinset

lemma go (r : M.Record) (x : Table I) (i : I) (h : M.visits r x i) :
    occurs M.top ((M.rest r).finish x) (M.endSet r x) (diag M.address i x) := by
  obtain ⟨p,hit,mem⟩ := h
  refine ⟨_,hit.trans (follow _ _ _ _),?_⟩
  intro j
  rw [endSet,mem_union,mem,List.mem_toFinset,← mem_cells (p ++ _),cells_append,cells_map,List.mem_append,mem_cells]

/-- Use a single exit for every diagonal execution reaching r on table x.
The arbitrary value for an unvisited record is never used for prediction. -/
def leave (r : M.Record) (x : Table I) : M.Record :=
  if h : ∃ i, M.visits r x i then
    M.put (u := (M.rest r).finish x) (R := M.endSet r x)
      ⟨_, M.go r x _ h.choose_spec⟩
  else r

lemma leave_info (r : M.Record) (x : Table I) (i : I) (h : M.visits r x i) :
    M.rest (M.leave r x) = (M.rest r).finish x ∧ M.past (M.leave r x) = M.endSet r x := by
  rw [leave,dif_pos (show ∃ i, M.visits r x i from ⟨i,h⟩)]
  exact ⟨M.put_rest _,rfl⟩

def diagram : Diagram A I M.Record G where
  top := M.top
  suffix := M.suffix
  address := M.address
  gate := M.gate
  past := M.past
  distinct _ _ h := Subtype.ext h
  legal := M.legal
  correct := M.correct
  real r := r.property
  leave := M.leave
  exit_visit r x i h := by
    obtain ⟨he,hp⟩ := M.leave_info r x i h
    change occurs M.top (M.rest (M.leave r x)) (M.past (M.leave r x)) _
    rw [he,hp]
    exact M.go _ _ _ h

def path (i : I) (x : Table I) := M.top.wires (diag M.address i x)
def pos (i : I) (x : Table I) (s : ℕ) := cut M.top (diag M.address i x) s

lemma reached (i : I) (x : Table I) (s : ℕ) :
    occurs M.top (M.pos i x s).rest ((cells (M.path i x)).take s).toFinset
      (diag M.address i x) := by
  refine ⟨_,(M.pos i x s).hit,fun j => ?_⟩
  rw [List.mem_toFinset,← mem_cells,(M.pos i x s).take]
  rfl

def row (x : Table I) (i : I) (s : ℕ) : M.Record :=
  M.put (u := (M.pos i x s).rest) (R := ((cells (M.path i x)).take s).toFinset)
    ⟨_,M.reached i x s⟩

lemma row_rest (x : Table I) (i : I) (s : ℕ) :
    M.rest (M.row x i s) = (M.pos i x s).rest := M.put_rest _

lemma row_past (x : Table I) (i : I) (s : ℕ) :
    M.past (M.row x i s) = ((cells (M.path i x)).take s).toFinset := rfl

lemma visit_row (x : Table I) (i : I) (s : ℕ) : M.visits (M.row x i s) x i := by
  rw [visits,M.row_rest,M.row_past]
  exact M.reached i x s

#print axioms diagram
#print axioms visit_row
end Model
end
end Revisit
