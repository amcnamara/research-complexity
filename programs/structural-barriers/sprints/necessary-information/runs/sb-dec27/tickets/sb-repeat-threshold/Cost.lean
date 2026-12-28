import Run

/-! Count distinct residuals with already paid continuations in a pool. -/
namespace Threshold.Tree
open Finset
open scoped Classical
noncomputable section

def nodes : Tree → Finset Tree
  | done b => {done b}
  | ask w f => insert (ask w f) ((f false).nodes ∪ (f true).nodes)

lemma self_mem (t : Tree) : t ∈ t.nodes := by
  cases t <;> simp [nodes]

lemma child_mem (w : Wire) (f : Bool → Tree) (b : Bool) :
    (f b).nodes ⊆ (ask w f).nodes := by
  rw [nodes]
  cases b
  · exact (subset_union_left.trans (subset_insert _ _))
  exact (subset_union_right.trans (subset_insert _ _))

/-- Each edge decreases the height, so identical residuals can be shared. -/
def height : Tree → ℕ
  | done _ => 0
  | ask _ f => max (f false).height (f true).height + 1

theorem acyclic (w : Wire) (f : Bool → Tree) (b : Bool) :
    (f b).height < (ask w f).height := by
  rw [height]
  cases b <;> omega

def cost (t : Tree) (S : Finset Tree) := (t.nodes \ S).card

lemma paid {t : Tree} {S : Finset Tree} (h : t.nodes ⊆ S) : t.cost S = 0 := by
  rw [cost,sdiff_eq_empty_iff_subset.mpr h,card_empty]

lemma extra (t : Tree) (S U : Finset Tree) :
    t.cost S ≤ t.cost (U ∪ S) + (U \ S).card := by
  have sub : t.nodes \ S ⊆ (t.nodes \ (U ∪ S)) ∪ (U \ S) := by
    intro j hj
    simp only [mem_sdiff,mem_union] at *
    tauto
  exact (card_le_card sub).trans (card_union_le _ _)

lemma question (S : Finset Tree) (w : Wire) (f : Bool → Tree) :
    (ask w f).cost S ≤ (f false).cost S + (f true).cost S + 1 := by
  have sub : (ask w f).nodes \ S ⊆
      insert (ask w f) (((f false).nodes \ S) ∪ ((f true).nodes \ S)) := by
    intro j hj
    simp only [nodes,mem_sdiff,mem_insert,mem_union] at *
    tauto
  exact (card_le_card sub).trans ((card_insert_le _ _).trans (Nat.add_le_add_right
    (card_union_le _ _) _))

lemma skipped (S : Finset Tree) (w : Wire) (t : Tree) :
    (skip w t).cost S ≤ t.cost S + 1 := by
  have sub : (skip w t).nodes \ S ⊆ insert (skip w t) (t.nodes \ S) := by
    intro j hj
    simp only [skip,nodes,mem_sdiff,mem_insert,mem_union] at *
    tauto
  exact (card_le_card sub).trans (card_insert_le _ _)

lemma cost_scan (S : Finset Tree) (cs : List ℕ) (t : Tree) :
    (scan cs t).cost S ≤ t.cost S + cs.length := by
  induction cs with
  | nil => exact le_rfl
  | cons j js ih =>
    exact (skipped S (.cell j) (scan js t)).trans (Nat.succ_le_succ ih)

lemma cost_discard (S : Finset Tree) (s t : ℕ) (u : Tree) :
    (discard s t u).cost S ≤ u.cost S + 2*t := by
  induction t generalizing s with
  | zero => exact le_rfl
  | succ t ih =>
    rw [discard]
    refine (skipped _ _ _).trans ?_
    have x := skipped S (.addr s true) (discard (s+1) t u)
    have y := ih (s+1)
    omega

lemma cost_pass (S : Finset Tree) (s : ℕ) (p f r : Bool) (d : ℕ) (e : ℕ → Bool → Tree)
    (ok : ∀ j < 2^d, ∀ q, (e j q).nodes ⊆ S) :
    (pass s p f r d e).cost S ≤ (if r then 3 else 1) * (2^d-1) := by
  induction d generalizing s p e with
  | zero => simp [pass,paid (ok 0 (by decide) p)]
  | succ d ih =>
    let child := fun b => pass (s+1) (p ^^ b) f r d (fun j q => e (gain b d+j) q)
    have ch (b : Bool) : (child b).cost S ≤ (if r then 3 else 1) * (2^d-1) := by
      apply ih
      intro j lj q
      apply ok
      rw [pow_succ]
      cases b <;> simp only [gain,if_true,Bool.false_eq_true,if_false] <;> omega
    rw [pass]
    refine (question _ _ _).trans ?_
    have a := ch false
    have b := ch true
    have x := skipped S (.addr s (!(side p f))) (child false)
    have y := skipped S (.addr s (!(side p f))) (child true)
    have pos := Nat.two_pow_pos d
    rw [pow_succ]
    change (if r then skip _ (child false) else child false).cost S +
      (if r then skip _ (child true) else child true).cost S + 1 ≤ _
    cases r <;> simp only [Bool.false_eq_true,if_false,if_true] at * <;> omega

lemma cost_start (S : Finset Tree) (s d : ℕ) (f r : Bool) (e : ℕ → Bool → Tree)
    (ok : ∀ j < 2^d, ∀ q, (e j q).nodes ⊆ S) :
    (start s d f r e).cost S ≤ (if r then 3 else 1) * (2^d-1) :=
  cost_pass _ _ _ _ _ _ _ ok

end
end Threshold.Tree
