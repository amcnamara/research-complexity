import Model

/-! Instantiate the complete lower bound from coverage, diagonal correctness,
and the set of residual trees supplied by the gates of a program. -/
namespace Revisit
open Finset Tree
open scoped Classical
noncomputable section

lemma residual {W : Type} (t : Tree W Bool) (y : W → Bool)
    (k : ℕ) (hk : k ≤ (t.wires y).length) :
    ∃ p u, Reaches y t p u ∧ (u.wires y).length = k := by
  induction t with
  | leaf b => exact ⟨[],leaf b,.here _,by simp [wires] at hk ⊢; exact hk.symm⟩
  | ask w f ih =>
    rcases hk.eq_or_lt with eq|lt
    · exact ⟨[],_,.here _,eq.symm⟩
    rw [wires,List.length_cons] at lt
    obtain ⟨p,u,hit,len⟩ := ih (y w) (Nat.le_of_lt_succ lt)
    exact ⟨_,_,.step hit,len⟩

namespace Model
variable {A I G : Type} [Fintype A] [DecidableEq A] [Fintype I] [DecidableEq I]
    (M : Model A I G)

include M in
lemma gates [Fintype G] : Fintype.card I + 1 ≤ Fintype.card G := by
  let y : Assignment A I := fun _ => false
  let len (g : G) := ((M.suffix g).wires y).length
  have sub : range (Fintype.card I + 1) ⊆ univ.image len := by
    intro k h
    have h1 := mem_range.mp h
    have h2 := stop_count (M.top.wires y)
    rw [complete M.legal y] at h2
    obtain ⟨p,u,hit,hu⟩ := residual M.top y k (by omega)
    obtain ⟨g,hg⟩ := M.closed _ _ _ hit
    exact mem_image.mpr ⟨g,mem_univ _,by unfold len; rw [hg,hu]⟩
  simpa using (card_le_card sub).trans card_image_le

def run (x : Table I) (r : M.Record) := ((M.rest r).chunk x).length

lemma run_row (x : Table I) (i : I) (s : ℕ) :
    M.run x (M.row x i s) = ((M.pos i x s).rest.chunk x).length := by
  rw [run,M.row_rest]

lemma past_exit (x : Table I) (i : I) (s : ℕ) (hs : s < Fintype.card I) :
    M.past (M.leave (M.row x i s) x) = M.past (M.row x i (s + M.run x (M.row x i s))) := by
  have le : s ≤ (cells (M.path i x)).length := by rw [path,complete M.legal]; exact hs.le
  rw [(M.leave_info _ _ _ (M.visit_row x i s)).2,endSet,M.row_past,M.row_rest,M.run_row,
    M.row_past,path,(M.pos i x s).extend le,List.toFinset_append,(M.pos i x s).take]

def paths (n : ℕ) (na : Fintype.card A = 2*n) (ni : Fintype.card I = 2^n)
    (x : Table I) : Paths M.diagram.records x n where
  row := M.row x
  pivot i := (cells (M.path i x)).idxOf i
  bounds i := stops (M.path i x)
  run := M.run x
  rank i s := by
    change (M.past (M.row x i s)).card = _
    rw [M.row_past,path,List.toFinset_card_of_nodup
      ((nodup M.legal _).sublist (List.take_sublist s _)),List.length_take,complete M.legal,ni]
  grow i s t h := by
    intro j hj
    exact (at_pivot M.legal (diag M.address i x) j t).mpr
      (((at_pivot M.legal (diag M.address i x) j s).mp hj).trans_le h)
  seen i s := at_pivot M.legal _ i s
  target i := (pivot_lt M.legal _ i).trans_le ni.le
  count i := by
    have b := M.legal.length (diag M.address i x)
    rw [Fintype.card_sum,na] at b
    have c := stop_count (M.path i x)
    rw [path,complete M.legal] at c
    unfold path
    omega
  stops i a h := (stop_le _ a h).trans ((complete M.legal _).trans ni).le
  visits i s _ := M.visit_row x i s
  pos i s h := by
    rw [M.run_row]
    exact (M.pos i x s).positive (by rw [complete M.legal,ni]; exact h) _
  end_past i s h := M.past_exit x i s (h.trans_le ni.ge)
  address i s h := by
    rw [M.run_row] at h ⊢
    exact (M.pos i x s).mark (by rw [complete M.legal,ni]; exact h)
  first i a h s hs := by
    rw [M.run_row]
    exact (M.pos i x s).next_mark h hs

include M in
theorem lower [Fintype G] (n : ℕ) (na : Fintype.card A = 2*n) (ni : Fintype.card I = 2^n) :
    n * 2^n ≤ 1352 * Fintype.card G := by
  have b := M.gates
  rw [ni] at b
  exact M.diagram.lower n ni b fun x => ⟨M.paths n na ni x⟩

#print axioms gates
#print axioms paths
#print axioms lower
end Model
end
end Revisit
