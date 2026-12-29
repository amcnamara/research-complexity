import Std

namespace Supplied

/- The address fixes a (possibly very large) adaptive decision rule.
   Its leaves may be arbitrary reports, including failure. -/
inductive Rule (I R O : Type) where
  | stop (o : O)
  | ask (i : I) (rest : R → Rule I R O)

variable {I R O : Type}
def run (x : I → R) : Rule I R O → O
  | .stop o => o
  | .ask i rest => run x (rest (x i))

def replies (x : I → R) : Rule I R O → List R
  | .stop _ => []
  | .ask i rest => x i :: replies x (rest (x i))

def sites (x : I → R) : Rule I R O → List I
  | .stop _ => []
  | .ask i rest => i :: sites x (rest (x i))

theorem trace_determines (p : Rule I R O) (x y : I → R)
    (h : replies x p = replies y p) :
    sites x p = sites y p ∧ run x p = run y p := by
  induction p with
  | stop _ => exact ⟨rfl, rfl⟩
  | ask i r ih =>
    simp only [replies, List.cons.injEq] at h
    obtain ⟨hx, he⟩ := h
    rw [← hx] at he
    simpa only [sites, run, ← hx, List.cons.injEq, true_and, eq_self] using ih (x i) he

theorem frozen (p : Rule I R O) (x y : I → R) (d : run x p ≠ run y p) :
    ∃ i ∈ sites x p, x i ≠ y i := by
  induction p with
  | stop _ => exact (d rfl).elim
  | ask i r ih =>
    by_cases h : x i = y i
    · obtain ⟨j, hj, ne⟩ := ih (x i) (by simpa only [run, ← h] using d)
      exact ⟨j, List.mem_cons_of_mem _ hj, ne⟩
    · exact ⟨i, List.mem_cons.mpr (Or.inl rfl), h⟩

/- Cells of the predicate that all marked records equal a specified tuple. -/
abbrev Cube (ι : Type) := ι → Bool
structure Cell (ι : Type) where
  fixed : ι → Prop
  value : Cube ι

variable {ι : Type}
def InCell (c : Cell ι) (z : Cube ι) := ∀ i, c.fixed i → z i = c.value i

theorem recover (c : Cell ι) (x y : Cube ι)
    (hx : InCell c x) (hy : InCell c y)
    (h : ∀ i, ¬c.fixed i → x i = y i) : x = y := by
  funext i
  by_cases f : c.fixed i
  · exact (hx i f).trans (hy i f).symm
  · exact h i f

variable [DecidableEq ι]
def flip (z : Cube ι) (i : ι) : Cube ι := fun j => if j = i then !(z j) else z j

theorem free_is_stable (c : Cell ι) (z : Cube ι) (record : Cube ι → R)
    (hz : InCell c z) (mono : ∀ x, InCell c x → record x = record z)
    (i : ι) (free : ¬c.fixed i) : record (flip z i) = record z := by
  apply mono
  intro j hj
  have d : j ≠ i := by rintro rfl; contradiction
  simpa [flip, d] using hz j hj

#print axioms trace_determines
#print axioms frozen
#print axioms recover
#print axioms free_is_stable
end Supplied
