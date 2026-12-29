import Mathlib.Data.Finset.Card

/- Available arcs already exclude all protected vertices and all old endpoints.
   A move either cuts a nonloop arc or replaces two loops by one directed edge. -/
namespace Hour04Pairs
open Finset
abbrev Arc := ℕ × ℕ

def Matching (E : Finset Arc) : Prop :=
  ∀ a ∈ E, ∀ b ∈ E, a.1 = b.1 ∨ a.2 = b.2 → a = b

def Move (E : Finset Arc) (a : Arc) : Prop :=
  a.1 ≠ a.2 ∧ (a ∈ E ∨ ((a.1,a.1) ∈ E ∧ (a.2,a.2) ∈ E))

def Apart (a b : Arc) : Prop :=
  a.1 ≠ b.1 ∧ a.1 ≠ b.2 ∧ a.2 ≠ b.1 ∧ a.2 ≠ b.2

theorem chooseMove {E : Finset Arc} (h : 1 < E.card) : ∃ a, Move E a := by
  by_cases H : ∃ a ∈ E, a.1 ≠ a.2
  · obtain ⟨a, ha, ne⟩ := H
    exact ⟨a, ne, Or.inl ha⟩
  have loop (a : Arc) (ha : a ∈ E) : a.1 = a.2 :=
    Classical.byContradiction (fun ne => H ⟨a, ha, ne⟩)
  obtain ⟨⟨x,u⟩, hx, ⟨y,v⟩, hy, ne⟩ := one_lt_card.mp h
  have xu : x = u := loop _ hx
  have yv : y = v := loop _ hy
  subst u
  subst v
  exact ⟨(x,y), fun e => ne (congrArg (fun t => (t,t)) e), Or.inr ⟨hx,hy⟩⟩

instance (a b : Arc) : Decidable (Apart a b) := by unfold Apart; infer_instance

def blocked (E : Finset Arc) (a : Arc) := E.filter (fun b => ¬ Apart a b)

theorem blocked_le {E : Finset Arc} (h : Matching E) {a : Arc}
    (act : Move E a) : (blocked E a).card ≤ 3 := by
  let L := E.filter (fun b => b.2 = a.1)
  let R := E.filter (fun b => b.1 = a.2)
  have l : L.card ≤ 1 := card_le_one.mpr (by
    intro b hb c hc
    obtain ⟨xb,yb⟩ := mem_filter.mp hb
    obtain ⟨xc,yc⟩ := mem_filter.mp hc
    exact h b xb c xc (Or.inr (yb.trans yc.symm)))
  have r : R.card ≤ 1 := card_le_one.mpr (by
    intro b hb c hc
    obtain ⟨xb,yb⟩ := mem_filter.mp hb
    obtain ⟨xc,yc⟩ := mem_filter.mp hc
    exact h b xb c xc (Or.inl (yb.trans yc.symm)))
  have incl : blocked E a ⊆ insert a (L ∪ R) := by
    intro b hb
    obtain ⟨be, clash⟩ := mem_filter.mp hb
    by_cases left : b.2 = a.1
    · exact mem_insert_of_mem (mem_union_left R (mem_filter.mpr ⟨be,left⟩))
    by_cases right : b.1 = a.2
    · exact mem_insert_of_mem (mem_union_right L (mem_filter.mpr ⟨be,right⟩))
    have same : b.1 = a.1 ∨ b.2 = a.2 := by
      by_contra bad
      exact clash ⟨fun e => bad (.inl e.symm), Ne.symm left, Ne.symm right,
        fun e => bad (.inr e.symm)⟩
    rcases act.2 with ae | ⟨xx,yy⟩
    · exact mem_insert.mpr (.inl (h b be a ae same))
    rcases same with fst | snd
    · exact (left (congrArg Prod.snd (h b be _ xx (.inl fst)))).elim
    · exact (right (congrArg Prod.fst (h b be _ yy (.inr snd)))).elim
  have := card_le_card incl
  have uhl := card_union_le L R
  have ihl := card_insert_le a (L ∪ R)
  omega

/-- An arbitrary partial permutation supplies enough vertex-disjoint moves. -/
theorem pack (k : ℕ) (E : Finset Arc) (h : Matching E) (size : 3*k ≤ E.card+1) :
    ∃ D : Finset Arc, D.card = k ∧ (∀ a ∈ D, Move E a) ∧
      (∀ a ∈ D, ∀ b ∈ D, a ≠ b → Apart a b) := by
  induction k generalizing E with
  | zero => exact ⟨∅, by simp⟩
  | succ k ih =>
    obtain ⟨a, act⟩ := chooseMove (E := E) (by omega)
    let S := E \ blocked E a
    have sub : S ⊆ E := sdiff_subset
    have rem : 3*k ≤ S.card+1 := by
      have eq : S.card + (blocked E a).card = E.card :=
        card_sdiff_add_card_eq_card (filter_subset _ _)
      have := blocked_le h act
      omega
    have hm : Matching S := fun b x c y => h b (sub x) c (sub y)
    obtain ⟨D, num, moves, disj⟩ := ih S hm rem
    have ok (b : Arc) (hb : b ∈ S) : Apart a b := by
      obtain ⟨be, outside⟩ := mem_sdiff.mp hb
      exact Classical.byContradiction fun bad => outside (mem_filter.mpr ⟨be,bad⟩)
    have fresh (b : Arc) (hb : b ∈ D) : Apart a b := by
      rcases (moves b hb).2 with inside | ⟨xx,yy⟩
      · exact ok _ inside
      exact ⟨(ok _ xx).1, (ok _ yy).1, (ok _ xx).2.2.1, (ok _ yy).2.2.1⟩
    have out : a ∉ D := fun inside => (fresh _ inside).1 rfl
    refine ⟨insert a D, (card_insert_of_not_mem out).trans (congrArg Nat.succ num), ?_, ?_⟩
    · intro b hb
      rcases mem_insert.mp hb with rfl | old
      · exact act
      obtain ⟨ne, eligible⟩ := moves b old
      exact ⟨ne, eligible.imp (fun v => sub v) (fun p => ⟨sub p.1, sub p.2⟩)⟩
    · intro b hb c hc ne
      rcases mem_insert.mp hb with rfl | old
      · exact fresh _ ((mem_insert.mp hc).resolve_left (Ne.symm ne))
      rcases mem_insert.mp hc with rfl | earlier
      · obtain ⟨w,x,y,z⟩ := fresh b old
        exact ⟨Ne.symm w,Ne.symm y,Ne.symm x,Ne.symm z⟩
      exact disj _ old _ earlier ne

/-- s counts observations in the reserved red pool, b in the active pool.
    r is the desired number of answers. F is the number of available arcs. -/
theorem single {r s b d F : ℕ} (h : 1 ≤ d) (odd : r % 2 = 1)
    (spares : s ≤ r-1) (budget : b+s ≤ d) (edges : 4*d ≤ F+2*b+2) :
    3*((s+1)/2) ≤ F+1 ∧ (s+1)/2 + (r-1-s)/2 = (r-1)/2 := by omega

theorem joint {r s b d F : ℕ} (hr : 3 ≤ r) (odd : r % 2 = 1)
    (spares : s ≤ r-1) (budget : b+s ≤ 2*d) (edges : 4*d ≤ F+2*b+1) :
    3*((s-1)/2) ≤ F+1 ∧ (s-1)/2 + min ((r-1-s)/2) ((r-3)/2) = (r-3)/2 := by omega

#print axioms pack
#print axioms single
#print axioms joint
end Hour04Pairs
