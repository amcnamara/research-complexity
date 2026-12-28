import Cost

/-! Both decreasing scans at a node are shared. Ascending scans use
global chains indexed just by the answer. Never expand the scans per digit. -/
namespace Threshold.Tree
open Finset
open scoped Classical
noncomputable section

lemma part (cs xs : List ℕ) (t : Tree) :
    (scan xs t).nodes ⊆ (scan (cs ++ xs) t).nodes := by
  induction cs with
  | nil => exact Subset.rfl
  | cons j js ih =>
    exact ih.trans (child_mem (.cell j) (fun _ => scan (js ++ xs) t) false)

lemma down_sub (l a b : ℕ) (le : a ≤ b) (t : Tree) :
    (down l a t).nodes ⊆ (down l b t).nodes := by
  have e : List.range' l b = List.range' l a ++ List.range' (l+a) (b-a) := by
    rw [List.range'_append_1,Nat.add_sub_of_le le]
  rw [down,down,e,List.reverse_append]
  exact part _ _ _

def pool (h : ℕ) := (finish h 0 false).nodes ∪ (finish h 0 true).nodes

lemma suffix (h l : ℕ) (b : Bool) : (finish h l b).nodes ⊆ pool h := by
  have sub : (finish h l b).nodes ⊆ (finish h 0 b).nodes := by
    by_cases le : l ≤ h
    · have e : List.range' 0 h = List.range' 0 l ++ List.range' l (h-l) := by
        simpa [Nat.add_sub_of_le le] using
          (List.range'_append_1 (s := 0) (m := l) (n := h-l)).symm
      rw [finish,finish,Nat.sub_zero,e]
      exact part _ _ _
    rw [finish,finish,Nat.sub_eq_zero_of_le (by omega : h ≤ l),List.range'_zero]
    simpa using part (List.range' 0 (h-0)) [] (done b)
  cases b
  · exact sub.trans subset_union_left
  exact sub.trans subset_union_right

lemma pool_size (h : ℕ) : (pool h).card ≤ 2*h + 2 := by
  have bound (b : Bool) : (finish h 0 b).nodes.card ≤ h+1 := by
    have e := cost_scan ∅ (List.range' 0 (h-0)) (done b)
    simpa [finish,cost,nodes,Nat.add_comm] using e
  exact (card_union_le _ _).trans ((Nat.add_le_add (bound false) (bound true)).trans
    (by omega))

lemma cost_rescue (S : Finset Tree) (h s l d t : ℕ) (sub : pool h ⊆ S) :
    (rescue h s l d t).cost S ≤ 3*(2^d-1)+2*t := by
  rw [rescue]
  exact (cost_discard _ _ _ _).trans (Nat.add_le_add_right
    (cost_start _ _ _ _ _ _ (fun _ _ _ => (suffix _ _ _).trans sub)) _)

def chain (h s l d t : ℕ) (kids : ℕ → Tree) (p : Bool) :=
  down l ((2^d - 1)*2^t) (decoder h s l d t kids p)

lemma cost_chain (S : Finset Tree) (h s l d t : ℕ) (kids : ℕ → Tree)
    (paidKids : ∀ j < 2^d, (kids j).nodes ⊆ S) (paidError : (rescue h s l d t).nodes ⊆ S)
    (p : Bool) : (chain h s l d t kids p).cost S ≤ 2^d-1 + (2^d-1)*2^t := by
  have small : (decoder h s l d t kids p).cost S ≤ 2^d-1 := by
    rw [decoder]
    refine (cost_start _ _ _ _ _ _ ?_).trans (by simp)
    intro j hj q
    split
    · exact paidKids j hj
    exact paidError
  rw [chain,down]
  refine (cost_scan _ _ _).trans ?_
  simpa using Nat.add_le_add_right small ((2^d-1)*2^t)

lemma cost_branch (S : Finset Tree) (h s l d t : ℕ) (kids : ℕ → Tree)
    (paidKids : ∀ j < 2^d, (kids j).nodes ⊆ S) (sub : pool h ⊆ S) :
    (branch h s l d t kids).cost S ≤ 6*(2^d-1) + 2*t + 2*((2^d-1)*2^t) := by
  let r := rescue h s l d t
  let A := r.nodes ∪ S
  let u := chain h s l d t kids false
  let v := chain h s l d t kids true
  let B := u.nodes ∪ A
  let C := v.nodes ∪ B
  have fk (j : ℕ) (hj : j < 2^d) : (kids j).nodes ⊆ A :=
    (paidKids j hj).trans subset_union_right
  have ac := cost_chain A h s l d t kids fk subset_union_left false
  have bc := cost_chain B h s l d t kids (fun j hj => (fk j hj).trans subset_union_right)
    (subset_union_left.trans subset_union_right) true
  let z := branch h s l d t kids
  have e : z.cost C ≤ 2^d - 1 := by
    unfold z branch
    refine (cost_start _ _ _ _ _ _ ?_).trans (by simp)
    intro j hj p
    have le := Nat.mul_le_mul_right (2^t) (show j ≤ 2^d-1 by omega)
    refine (down_sub _ _ _ le _).trans ?_
    cases p
    · exact subset_union_left.trans subset_union_right
    exact subset_union_left
  have h0 : z.cost S ≤ z.cost A + r.cost S := extra z S r.nodes
  have h1 : z.cost A ≤ z.cost B + u.cost A := extra z A u.nodes
  have h2 : z.cost B ≤ z.cost C + v.cost B := extra z B v.nodes
  have hr := cost_rescue S h s l d t sub
  change z.cost S ≤ _
  change u.cost A ≤ _ at ac
  change v.cost B ≤ _ at bc
  change r.cost S ≤ _ at hr
  omega

end
end Threshold.Tree
