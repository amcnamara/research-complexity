import Pasts
import Mathlib.Data.Fintype.Card
import Mathlib.Data.List.Duplicate

/-! A path in the gate unfolding is specified by an actual assignment.
Mark a leaf by the table set used on that continuation, even for branches
inconsistent with the earlier visit. -/
namespace Revisit.Tree
open Finset

variable {W : Type}

def wires : Tree W Bool → (W → Bool) → List W
  | leaf _, _ => []
  | ask w f, y => w :: (f (y w)).wires y

inductive Reaches (y : W → Bool) : Tree W Bool → List W → Tree W Bool → Prop
  | here (t) : Reaches y t [] t
  | step {w f p u} : Reaches y (f (y w)) p u → Reaches y (ask w f) (w :: p) u

variable {t u : Tree W Bool} {p : List W} {x y : W → Bool}

lemma Reaches.change (h : Reaches x t p u) (same : ∀ w ∈ p, x w = y w) :
    Reaches y t p u := by
  induction h with
  | here => exact .here _
  | @step w f p u _ ih =>
    apply Reaches.step
    rw [← same w (List.mem_cons_self)]
    exact ih fun j hj => same j (List.mem_cons_of_mem _ hj)

lemma Reaches.concat (h : Reaches x t p u) : t.wires x = p ++ u.wires x := by
  induction h with
  | here => rfl
  | step _ ih => rw [wires,ih,List.cons_append]

lemma Reaches.tail (h : Reaches x t p u) : u.result x = t.result x := by
  induction h with
  | here => rfl
  | step _ ih => rw [result]; exact ih

lemma on_path (t : Tree W Bool) (same : ∀ w ∈ t.wires x, x w = y w) :
    t.result x = t.result y := by
  induction t with
  | leaf _ => rfl
  | ask w f ih =>
    rw [wires] at same
    rw [result,result,← same w List.mem_cons_self]
    exact ih _ (fun j hj => same j (List.mem_cons_of_mem _ hj))

variable [DecidableEq W]
lemma count (t : Tree W Bool) (old : Finset W) (y : W → Bool) :
    t.repeats old y + (old ∪ (t.wires y).toFinset).card = old.card + (t.wires y).length := by
  induction t generalizing old with
  | leaf => simp [wires,repeats]
  | ask w f ih =>
    have step := ih (y w) (insert w old)
    rw [wires,List.toFinset_cons,union_insert,← insert_union,List.length_cons,repeats]
    by_cases h : w ∈ old
    · rw [if_pos h]
      have eq := congrArg Finset.card (insert_eq_of_mem h)
      omega
    rw [if_neg h]
    have eq := card_insert_of_not_mem h
    omega

variable {I : Type} [Fintype I]

def stamp (cell : I → W) : Tree W Bool → Finset W → Tree W (Finset I)
  | leaf _, seen => leaf (univ.filter fun i => cell i ∈ seen)
  | ask w f, seen => ask w (fun b => stamp cell (f b) (insert w seen))

lemma stamp_result (cell : I → W) (t : Tree W Bool) (seen : Finset W) (i : I) (x : W → Bool) :
    i ∈ (stamp cell t seen).result x ↔ cell i ∈ seen ∨ cell i ∈ t.wires x := by
  induction t generalizing seen with
  | leaf => simp [stamp,result,wires]
  | ask w f ih =>
    rw [stamp,result,ih,wires,List.mem_cons,mem_insert]
    tauto

lemma stamp_count (cell : I → W) (t : Tree W Bool) (seen old : Finset W) (x : W → Bool) :
    (stamp cell t seen).repeats old x = t.repeats old x := by
  induction t generalizing seen old with
  | leaf => rfl
  | ask w f ih => rw [stamp,repeats,repeats,ih]

variable [Fintype W] {cell : I → W}

/-- Full coverage of all wires, with at most one extra test in total
and exactly one test of each table coordinate. -/
structure Legal (t : Tree W Bool) (cell : I → W) : Prop where
  cover : ∀ x w, w ∈ t.wires x
  length : ∀ x, (t.wires x).length ≤ Fintype.card W + 1
  table : ∀ x i, (t.wires x).count (cell i) = 1

omit [Fintype I] in
theorem remaining (ok : Legal t cell) (h : Reaches x t p u) (i : I) :
    cell i ∈ u.wires x ↔ cell i ∉ p := by
  have c := ok.table x i
  rw [h.concat,List.count_append] at c
  rw [← List.count_pos_iff, ← List.count_pos_iff]
  omega

theorem certified [DecidableEq I] (ok : Legal t cell) (h : Reaches x t p u)
    {R : Finset I} (mem : ∀ i, i ∈ R ↔ cell i ∈ p) :
    (stamp cell u ∅).forces p.toFinset x 1 Rᶜ := by
  intro y same
  have visit := h.change (y := y) (fun w hw => (same w (List.mem_toFinset.mpr hw)).symm)
  constructor
  · ext i
    rw [stamp_result,mem_compl,mem,remaining ok visit]
    simp
  have all : (t.wires y).toFinset = univ :=
    eq_univ_of_forall fun w => List.mem_toFinset.mpr (ok.cover y w)
  rw [visit.concat,List.toFinset_append] at all
  have num := count u p.toFinset y
  rw [all,card_univ] at num
  have bound := ok.length y
  rw [visit.concat,List.length_append] at bound
  rw [stamp_count]
  have short := p.toFinset_card_le
  omega

#print axioms Reaches.change
#print axioms on_path
#print axioms certified
end Revisit.Tree
