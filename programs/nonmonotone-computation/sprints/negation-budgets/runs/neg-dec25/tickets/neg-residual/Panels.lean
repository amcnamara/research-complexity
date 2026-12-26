import UnmatchedRowsAndColumns

/-! A reserved row prevents leakage in the first panel. The joint
upper bound uses two strict majority tests on the common rectangle. -/

namespace Panels
open UnmatchedRowsAndColumns

private theorem distinct_le {xs ys : List Nat} (nd : xs.Nodup) (sub : xs ⊆ ys) :
    xs.length ≤ ys.length := by
  induction xs generalizing ys with
  | nil => simp
  | cons x xs ih =>
    obtain ⟨hne, hnd⟩ := List.nodup_cons.mp nd
    have hx : x ∈ ys := sub (by simp)
    have hp : 0 < ys.length := List.length_pos_of_mem hx
    have sub' : xs ⊆ ys.erase x := by
      intro a ha
      have : a ≠ x := by rintro rfl; contradiction
      exact (List.mem_erase_of_ne this).mpr (sub (List.mem_cons_of_mem _ ha))
    have bound := ih hnd sub'
    rw [List.length_erase_of_mem hx] at bound
    simp only [List.length_cons]
    omega

/-- Within the pivot square all new edges have their rows on a list
strictly shorter than the deficiency. Old edges need not avoid that list. -/
theorem protected_square (v : Nat) (old new : Graph) (F : List Edge)
    (maximalSize : Maximum old F) (rows : List Nat)
    (spare : F.length + rows.length < v)
    (uses : ∀ e, new e = true → e.1 ∈ rows)
    (M : List Edge) (hm : Matching (fun e => old e || new e) M) :
    M.length < v := by
  have hold : Matching old (M.filter old) :=
    ⟨hm.1.filter _, fun _ h => (List.mem_filter.mp h).2⟩
  let rest := M.filter (fun e => !old e)
  have hd : (rest.map Prod.fst).Nodup := by
    apply List.pairwise_map.mpr
    exact (hm.1.filter _).imp (fun h => h.1)
  have hs : rest.map Prod.fst ⊆ rows := by
    intro i hi
    obtain ⟨e, he, rfl⟩ := List.mem_map.mp hi
    obtain ⟨em, absent⟩ := List.mem_filter.mp he
    apply uses
    have edge := hm.2 e em
    simpa [(Bool.not_eq_true' _).mp absent] using edge
  have hnew := distinct_le hd hs
  rw [List.length_map] at hnew
  have split := (List.filter_append_perm old M).length_eq
  rw [List.length_append] at split
  have hbound := maximalSize.2 _ hold
  unfold rest at hnew
  omega

def maj (names : List Nat) (f : Nat → Bool) : Bool :=
  decide (names.length < 2 * (names.filter f).length)

private theorem forced (names : List Nat) (keep f : Nat → Bool) (bit : Bool)
    (many : names.length < 2 * (names.filter keep).length)
    (same : ∀ i ∈ names, keep i = true → f i = bit) :
    maj names f = bit := by
  have h : (names.filter keep).length ≤
      (names.filter (fun i => f i == bit)).length := by
    clear many
    induction names with
    | nil => simp
    | cons a l ih =>
      have tail := ih (fun i hi => same i (by simp [hi]))
      cases h : keep a with
      | false =>
        simp only [List.filter_cons, h, Bool.false_eq_true, if_false]
        split
        · simp only [List.length_cons]; omega
        · exact tail
      | true =>
        have ha := same a (by simp) h
        simpa [List.filter_cons, h, ha] using tail
  have split := (List.filter_append_perm f names).length_eq
  rw [List.length_append] at split
  cases bit with
  | false =>
    simp [maj] at h ⊢
    omega
  | true =>
    simp [maj] at h ⊢
    change (names.filter keep).length ≤ (names.filter f).length at h
    omega

theorem rectangle (rows cols : List Nat) (r c : Nat → Bool) (g : Graph) (bit : Bool)
    (hr : rows.length < 2 * (rows.filter r).length)
    (hc : cols.length < 2 * (cols.filter c).length)
    (cells : ∀ i ∈ rows, r i = true → ∀ j ∈ cols, c j = true → g (i,j) = bit) :
    maj rows (fun i => maj cols (fun j => g (i,j))) = bit := by
  apply forced rows r _ bit hr
  intro i hi ri
  exact forced cols c _ bit hc (cells i hi ri)

#print axioms protected_square
#print axioms rectangle
end Panels
