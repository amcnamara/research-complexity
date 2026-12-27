import Mathlib.Data.Fintype.Card
import Mathlib.Data.Finset.Card
import Mathlib.Data.List.Nodup

/-! Independent merge test for partially covered read-once paths.
A labelled edge records which input was read. Forget its answer.
Use only structural hypotheses on complete paths. -/

namespace OmissionCheck
open Finset
variable {V W : Type}

inductive Walk (e : V → W → V → Prop) : V → List W → V → Prop
  | nil (v) : Walk e v [] v
  | step {u v t i p} : e u i v → Walk e v p t → Walk e u (i :: p) t

variable {e : V → W → V → Prop} {u v t : V} {p q : List W}

lemma Walk.join (l : Walk e u p v) (r : Walk e v q t) : Walk e u (p ++ q) t := by
  induction l with
  | nil => exact r
  | step edge _ ih => exact .step edge (ih r)

variable [Fintype W] [DecidableEq W]

structure Rules (e : V → W → V → Prop) (root : V) (halt : V → Prop)
    (required : Finset W) (s : ℕ) : Prop where
  complete : ∀ {t p}, Walk e root p t → halt t →
    p.Nodup ∧ required ⊆ p.toFinset ∧ Fintype.card W ≤ p.length + s

variable {root : V} {halt : V → Prop} {required : Finset W} {s : ℕ}

open scoped Classical
noncomputable def past (e : V → W → V → Prop) (root v : V) : Finset W :=
  univ.filter fun i => ∃ p, Walk e root p v ∧ i ∈ p

noncomputable def future (e : V → W → V → Prop) (halt : V → Prop) (v : V) : Finset W :=
  univ.filter fun i => ∃ q t, Walk e v q t ∧ halt t ∧ i ∈ q

lemma before (l : Walk e root p v) : p.toFinset ⊆ past e root v := by
  intro i hi
  exact mem_filter.mpr ⟨mem_univ _,p,l,List.mem_toFinset.mp hi⟩

lemma after (r : Walk e v q t) (h : halt t) : q.toFinset ⊆ future e halt v := by
  intro i hi
  exact mem_filter.mpr ⟨mem_univ _,q,t,r,h,List.mem_toFinset.mp hi⟩

variable (rules : Rules e root halt required s)
include rules

theorem separate (v : V) : Disjoint (past e root v) (future e halt v) := by
  apply disjoint_left.mpr
  intro i hp hq
  obtain ⟨p,l,ip⟩ := (mem_filter.mp hp).2
  obtain ⟨q,t,r,ht,iq⟩ := (mem_filter.mp hq).2
  exact (List.nodup_append.mp (rules.complete (l.join r) ht).1).2.2 ip iq

/-- Each required wire in the union really occurs on every prefix here. -/
theorem required_agreement (l : Walk e root p v) (r : Walk e v q t) (h : halt t) :
    required ∩ past e root v ⊆ p.toFinset := by
  intro i hi
  obtain ⟨req,was⟩ := mem_inter.mp hi
  have seen := List.mem_toFinset.mp ((rules.complete (l.join r) h).2.1 req)
  exact List.mem_toFinset.mpr ((List.mem_append.mp seen).resolve_right
    (fun got => disjoint_left.mp (separate rules v) was (after r h (List.mem_toFinset.mpr got))))

/-- Even when the number of incoming histories is unbounded, these three
deficits together spend exactly the omissions of this one concatenation. -/
theorem split_budget (l : Walk e root p v) (r : Walk e v q t) (h : halt t) :
    let P := past e root v
    let S := future e halt v
    (P \ p.toFinset).card + (univ \ (P ∪ S)).card + (S \ q.toFinset).card =
        Fintype.card W - (p ++ q).length ∧
    Fintype.card W - (p ++ q).length ≤ s := by
  dsimp only
  obtain ⟨nodup,_,len⟩ := rules.complete (l.join r) h
  obtain ⟨ndp,ndq,_⟩ := List.nodup_append.mp nodup
  have a := card_le_card (before l)
  have b := card_le_card (after r h)
  have z := card_le_card (subset_univ (past e root v ∪ future e halt v))
  rw [card_union_of_disjoint (separate rules v),card_univ] at z
  rw [card_sdiff (before l),card_sdiff (after r h),
    card_sdiff (subset_univ _),card_union_of_disjoint (separate rules v),card_univ]
  rw [List.toFinset_card_of_nodup ndp] at a ⊢
  rw [List.toFinset_card_of_nodup ndq] at b ⊢
  rw [List.length_append] at len ⊢
  omega

/-- A transition brings its own label into the union, in addition to
any other labels contributed by new histories at the destination. -/
theorem advance {i : W} (l : Walk e root p u) (step : e u i v)
    (r : Walk e v q t) (h : halt t) : past e root u ⊂ past e root v := by
  have add (a : List W) (w : Walk e root a u) : Walk e root (a ++ [i]) v :=
    w.join (.step step (.nil v))
  constructor
  · intro j was
    obtain ⟨a,w,seen⟩ := (mem_filter.mp was).2
    exact before (add a w) (List.mem_toFinset.mpr (List.mem_append.mpr (Or.inl seen)))
  intro back
  have was : i ∈ past e root u := back (before (add p l) (by simp))
  exact disjoint_left.mp (separate rules u) was
    (after (.step step r) h (by simp))

omit rules in
theorem table_growth (w : Walk e u p v) (root : V) (table : Finset W) :
    ((past e root v ∩ table) \ (past e root u ∩ table)).card ≤
      (past e root v).card - (past e root u).card := by
  have inc : past e root u ⊆ past e root v := by
    intro j was
    obtain ⟨a,g,seen⟩ := (mem_filter.mp was).2
    exact before (g.join w) (List.mem_toFinset.mpr (List.mem_append.mpr (Or.inl seen)))
  rw [← card_sdiff inc]
  apply card_le_card
  intro i hi
  obtain ⟨here,no⟩ := mem_sdiff.mp hi
  obtain ⟨later,cell⟩ := mem_inter.mp here
  exact mem_sdiff.mpr ⟨later,fun early => no (mem_inter.mpr ⟨early,cell⟩)⟩

#print axioms separate
#print axioms required_agreement
#print axioms split_budget
#print axioms advance
#print axioms table_growth
end OmissionCheck
