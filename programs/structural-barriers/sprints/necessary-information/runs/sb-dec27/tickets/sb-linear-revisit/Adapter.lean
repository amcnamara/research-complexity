import Separate

/-! Recover the projected suffix and its head from each physical gate's
unfolding, at every actual table rank. -/
namespace Revisit.Model
open Tree Finset
open scoped Classical
noncomputable section
variable {A I G : Type} [Fintype A] [DecidableEq A] [Fintype I] [DecidableEq I]
  {k n : ℕ} (M : Model A I G k) (x : Table I)

omit [Fintype I] in
lemma piece (p c q : List I) (nd : (p ++ (c ++ q)).Nodup)
    (t : ℕ) (ht : t ≤ c.length) :
    ((p ++ (c ++ q)).take (p.length+t)).toFinset \
      ((p ++ (c ++ q)).take p.length).toFinset = (c.take t).toFinset := by
  rw [List.take_append,List.take_append_of_le_length ht,List.take_left,List.toFinset_append]
  ext i
  rw [mem_sdiff,mem_union]
  have dis := (List.nodup_append.mp nd).2.2
  have fresh (hi : i ∈ (c.take t).toFinset) : i ∉ p.toFinset := by
    intro old
    exact dis (List.mem_toFinset.mp old) (List.mem_append.mpr
      (Or.inl (List.mem_of_mem_take (List.mem_toFinset.mp hi))))
  exact ⟨fun h => h.1.resolve_left h.2,fun hi => ⟨Or.inr hi,fresh hi⟩⟩

lemma segment (i : I) (s : ℕ) (hs : s < Fintype.card I) :
    s + M.run x (M.row x i s) ≤ Fintype.card I ∧
      ∀ t ≤ M.run x (M.row x i s),
        M.past (M.row x i (s+t)) \ M.past (M.row x i s) =
          (((M.suffix (M.gate (M.row x i s))).chunk x).take t).toFinset := by
  let y := diag M.address i x
  let c := M.pos i x s
  have decomp : cells (M.path i x) = cells c.past ++
      (c.rest.chunk x ++ cells ((c.rest.finish x).wires y)) := by
    change cells (M.top.wires (diag M.address i x)) = _
    rw [c.hit.concat,(follow c.rest M.address i x).concat,cells_append,cells_append,cells_map]
  have plen : (cells c.past).length = s := c.length (by rw [complete M.legal]; exact hs.le)
  have all : (cells (M.path i x)).length = Fintype.card I := complete M.legal _
  have nd : (cells (M.path i x)).Nodup := nodup M.legal _
  rw [decomp,List.length_append,List.length_append,plen] at all
  rw [decomp] at nd
  rw [M.run_row]
  refine ⟨?_,?_⟩
  · change s + (c.rest.chunk x).length ≤ _
    omega
  intro t ht
  have h := piece _ _ _ nd t ht
  rw [plen,← decomp] at h
  rw [M.row_past,M.row_past]
  change _ = (((M.rest (M.row x i s)).chunk x).take t).toFinset
  rw [M.row_rest]
  exact h

def scan (na : Fintype.card A = 2*n) (ni : Fintype.card I = 2^n) :
    Gap.Scan (M.paths n na ni x) G where
  gate := M.gate
  len g := ((M.suffix g).chunk x).length
  head g := (((M.suffix g).chunk x).take 1).toFinset
  tail g := ((M.suffix g).chunk x).toFinset
  one g := by
    refine (List.toFinset_card_le _).trans ?_
    rw [List.length_take]
    exact min_le_left _ _
  time _ := rfl
  limit i s h := ((M.segment x i s (h.trans_le ni.ge)).1).trans ni.le
  step i s h := by
    have pos := (M.paths n na ni x).pos i s h
    exact ((M.segment x i s (h.trans_le ni.ge)).2 1 pos).le
  ends i s h := by
    have eq := (M.segment x i s (h.trans_le ni.ge)).2 _ le_rfl
    change _ = (((M.rest (M.row x i s)).chunk x).take
      ((M.rest (M.row x i s)).chunk x).length).toFinset at eq
    rw [List.take_length] at eq
    exact eq

#print axioms scan
end
end Revisit.Model
