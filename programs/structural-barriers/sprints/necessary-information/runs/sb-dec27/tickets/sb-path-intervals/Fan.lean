import Blocks

/-!
Count the subtrees below a common layer without duplicating merges.
The descendants of a root reaching the last surviving layer are
charged first. Remove them and iterate with one fewer state per layer.
-/

namespace Adaptive
open Finset

theorem capacity_floor (d b w : ℕ) : d * w ≤ capacity d (b+1) w := by
  induction w with
  | zero => simp
  | succ w ih => rw [capacity_step, Nat.mul_succ]; omega

namespace Plan
variable {n : ℕ} {S : Type} [DecidableEq S] (P : Plan n S)

omit [DecidableEq S] in
theorem width_zero {A : Finset (Node S)} (bound : thin A 0) : A = ∅ := by
  apply not_nonempty_iff_eq_empty.mp
  rintro ⟨x,hx⟩
  have : 0 < (A.filter (fun y => y.1 = x.1)).card :=
    card_pos.mpr ⟨x,mem_filter.mpr ⟨hx,rfl⟩⟩
  exact (not_lt_of_ge (bound x.1)) this

/-- The extra d*w pays for the window *above* the common layer.
The induction removes a root together with all its descendants.
The excluded set stays closed even when roots share descendants. -/
theorem fan {A : Finset (Node S)} {u d b : ℕ}
    (closedA : P.closed A)
    (cover : ∀ x ∈ A, ∃ s, (u,s) ∈ A ∧ x ∈ P.reach u s)
    (budget : ∀ s, (u,s) ∈ A → ∀ B w, P.closed B → thin (P.reach u s \ B) w →
      P.cost (P.reach u s \ B) ≤ capacity d b w)
    (B : Finset (Node S)) (w : ℕ) (hb : P.closed B) (bound : thin (A \ B) w) :
    P.cost (A \ B) + d * w ≤ capacity d (b+1) w := by
  induction w generalizing B with
  | zero => rw [width_zero bound]; simp [cost]
  | succ w ih =>
    by_cases live : (A \ B).Nonempty
    · obtain ⟨y,hy,last⟩ := exists_min_image (A \ B) Prod.fst live
      obtain ⟨ya,yb⟩ := mem_sdiff.mp hy
      obtain ⟨s,hs,yr⟩ := cover y ya
      let R := P.reach u s
      have sub : R ⊆ A := closedA _ hs
      have first : P.cost (R \ B) ≤ capacity d b (w+1) :=
        budget s hs B (w+1) hb (thin_sub bound (sdiff_subset_sdiff sub Subset.rfl))
      have less : thin (A \ (B ∪ R)) w := by
        intro k
        let same (x : Node S) := x.1 = k
        let C := A \ (B ∪ R)
        change (C.filter same).card ≤ w
        by_cases now : (C.filter same).Nonempty
        · obtain ⟨z,hz⟩ := now
          obtain ⟨zc,zk⟩ := mem_filter.mp hz
          have into : C ⊆ A \ B := sdiff_subset_sdiff Subset.rfl subset_union_left
          obtain ⟨r,_,zr⟩ := cover z (mem_sdiff.mp zc).1
          obtain ⟨x,hx,ex⟩ := P.no_gap hb (mem_sdiff.mpr ⟨yr,yb⟩)
            (last z (into zc)) (P.below zr)
          obtain ⟨xr,xb⟩ := mem_sdiff.mp hx
          have strict : C.filter same ⊂ (A \ B).filter same := by
            refine (ssubset_iff_of_subset (filter_subset_filter same into)).mpr ⟨x,?_,?_⟩
            · exact mem_filter.mpr ⟨mem_sdiff.mpr ⟨sub xr,xb⟩,ex.trans zk⟩
            · intro bad
              exact (mem_sdiff.mp (mem_filter.mp bad).1).2 (mem_union_right _ xr)
          exact Nat.le_of_lt_succ ((card_lt_card strict).trans_le (bound k))
        · rw [not_nonempty_iff_eq_empty.mp now, card_empty]
          exact Nat.zero_le _
      have rest := ih _ (P.closed_union hb (P.closed_reach u s)) less
      change P.cost (A \ (B ∪ R)) + d*w ≤ capacity d (b+1) w at rest
      have decomp : A \ B = (R \ B) ∪ (A \ (B ∪ R)) := by
        ext x
        have one : x ∈ R → x ∈ A := fun h => sub h
        simp only [mem_sdiff,mem_union]
        tauto
      have split : P.cost (A \ B) ≤ P.cost (R \ B) + P.cost (A \ (B ∪ R)) := by
        unfold cost
        rw [decomp,filter_union]
        exact card_union_le _ _
      rw [capacity_step,Nat.mul_succ]
      omega
    · rw [not_nonempty_iff_eq_empty.mp live]
      simpa [cost] using capacity_floor d b (w+1)

theorem at_layer {x : Node S} {t u : ℕ} {s : S} (h : x ∈ P.reach t s)
    (lo : x.1 ≤ u) (hi : u ≤ t) : ∃ r, (u,r) ∈ P.reach t s ∧ x ∈ P.reach u r := by
  induction t generalizing s with
  | zero =>
    have : u = 0 := by omega
    subst u
    exact ⟨s,P.root _ _,h⟩
  | succ t ih =>
    by_cases e : u = t+1
    · subst u
      exact ⟨s,P.root _ _,h⟩
    rw [reach,mem_insert,mem_union] at h
    rcases h with rfl | l | r
    · simp only at lo; omega
    · obtain ⟨q,hq,hx⟩ := ih l (by omega)
      exact ⟨q,by rw [reach]; exact mem_insert_of_mem (mem_union_left _ hq),hx⟩
    · obtain ⟨q,hq,hx⟩ := ih r (by omega)
      exact ⟨q,by rw [reach]; exact mem_insert_of_mem (mem_union_right _ hq),hx⟩

#print axioms fan
end Plan
end Adaptive
