import Bridge

/-! Project an actual path onto its table permutation. For each address
test remember how many table tests precede it, ignoring multiplicities. -/
namespace Revisit
open Finset Tree
variable {A I : Type}

def cells : List (A ⊕ I) → List I
  | [] => []
  | .inl _ :: l => cells l
  | .inr i :: l => i :: cells l

def stops : List (A ⊕ I) → Finset ℕ
  | [] => ∅
  | .inl _ :: l => insert 0 (stops l)
  | .inr _ :: l => (stops l).image Nat.succ

lemma cells_append (p q : List (A ⊕ I)) : cells (p ++ q) = cells p ++ cells q := by
  induction p with
  | nil => rfl
  | cons a _ ih => cases a <;> simp [cells,ih]

lemma cells_map (l : List I) : cells (l.map (Sum.inr : I → A ⊕ I)) = l := by
  induction l <;> simp_all [cells]

lemma mem_cells (p : List (A ⊕ I)) (i : I) : i ∈ cells p ↔ Sum.inr i ∈ p := by
  induction p with
  | nil => simp [cells]
  | cons a _ ih => cases a <;> simp [cells,ih]

attribute [-instance] Sum.instBEq in
lemma count_cells [DecidableEq A] [DecidableEq I] (p : List (A ⊕ I)) (i : I) :
    (cells p).count i = p.count (Sum.inr i) := by
  induction p with
  | nil => rfl
  | cons a _ ih => cases a <;> simp [cells,List.count_cons,ih,beq_iff_eq]

lemma stops_append (p q : List (A ⊕ I)) (j : ℕ) : j ∈ stops (p ++ q) ↔
    j ∈ stops p ∨ ∃ k ∈ stops q, j = (cells p).length + k := by
  induction p generalizing j with
  | nil => simp [stops,cells]
  | cons a p ih =>
    cases a with
    | inl => simp [stops,cells,ih,or_assoc]
    | inr =>
      cases j with
      | zero => simp [stops,cells,Nat.succ_add]
      | succ j => simp [stops,cells,Nat.succ_add,ih]

lemma stop_le (p : List (A ⊕ I)) (j : ℕ) (h : j ∈ stops p) :
    j ≤ (cells p).length := by
  induction p generalizing j with
  | nil => simp [stops] at h
  | cons a p ih =>
    cases a with
    | inl =>
      rcases mem_insert.mp h with rfl|hh
      · exact Nat.zero_le _
      exact ih j hh
    | inr =>
      obtain ⟨k,hk,rfl⟩ := mem_image.mp h
      exact Nat.succ_le_succ (ih k hk)

lemma stop_count (p : List (A ⊕ I)) :
    (stops p).card + (cells p).length ≤ p.length := by
  induction p with
  | nil => simp [stops,cells]
  | cons a p ih =>
    cases a with
    | inl =>
      rw [stops,cells,List.length_cons]
      have := card_insert_le 0 (stops p)
      omega
    | inr =>
      rw [stops,cells,List.length_cons,List.length_cons]
      have := card_image_le (s := stops p) (f := Nat.succ)
      omega

variable [Fintype A] [DecidableEq A] [Fintype I] [DecidableEq I]
    {T : Tree (A ⊕ I) Bool} (ok : Legal T Sum.inr) (y : Assignment A I)
include ok

lemma nodup : (cells (T.wires y)).Nodup :=
  List.nodup_iff_count_le_one.mpr fun i => by rw [count_cells,ok.table]

lemma complete : (cells (T.wires y)).length = Fintype.card I := by
  have full : (cells (T.wires y)).toFinset = univ := eq_univ_of_forall
    fun i => List.mem_toFinset.mpr ((mem_cells _ _).mpr (ok.cover y _))
  rw [← List.toFinset_card_of_nodup (nodup ok y),full,card_univ]

lemma pivot_lt (i : I) : (cells (T.wires y)).idxOf i < Fintype.card I :=
  (complete ok y) ▸ List.idxOf_lt_length ((mem_cells _ i).mpr (ok.cover y _))

lemma at_pivot (i : I) (s : ℕ) :
    i ∈ ((cells (T.wires y)).take s).toFinset ↔ (cells (T.wires y)).idxOf i < s := by
  rw [List.mem_toFinset,List.mem_take_iff_getElem]
  constructor
  · rintro ⟨j,hj,rfl⟩
    rw [List.idxOf_getElem (nodup ok y)]
    exact (lt_min_iff.mp hj).1
  intro h
  have b := List.idxOf_lt_length ((mem_cells _ i).mpr (ok.cover y _))
  exact ⟨_,lt_min h b,List.getElem_idxOf b⟩

end Revisit
