import Fan

/-!
A separated set of marked layers in a restricted layered program.
Adapted from sb-path-intervals/Fan.lean and Window.lean at
4728b27b2d75b9f3d15ee38a42b893b333166246. Charge a single
selected mark in a whole window, including at shared descendants.
-/

namespace Adaptive

def windows : ℕ → ℕ → ℕ
  | 0, _ => 0
  | b+1, w => (w+b).choose w

lemma windows_step (b w : ℕ) :
    windows (b+1) (w+1) = windows b (w+1) + windows (b+1) w := by
  cases b with
  | zero => simp [windows]
  | succ b =>
    simp only [windows]
    rw [show w+1+(b+1) = (w+(b+1))+1 by omega,
      Nat.choose_succ_succ, show w+1+b = w+(b+1) by omega, Nat.add_comm]

namespace Plan
open Finset
variable {n : ℕ} {S : Type} [DecidableEq S] (P : Plan n S)
variable (J : Finset (Node S))

def picked (F : Finset (Node S)) :=
  (F.filter fun x => x ∈ J ∧ P.marked x).card

/-- Remove the descendants of one root reaching the last occupied
layer. The remaining layer widths drop even in the presence of merges. -/
theorem separated_fan {A : Finset (Node S)} {u b : ℕ}
    (closedA : P.closed A)
    (cover : ∀ x ∈ A, ∃ s, (u,s) ∈ A ∧ x ∈ P.reach u s)
    (budget : ∀ s, (u,s) ∈ A → ∀ B w, P.closed B → thin (P.reach u s \ B) w →
      P.picked J (P.reach u s \ B) ≤ windows b w)
    (B : Finset (Node S)) (w : ℕ) (hb : P.closed B) (bound : thin (A \ B) w) :
    P.picked J (A \ B) + 1 ≤ windows (b+1) w := by
  induction w generalizing B with
  | zero => rw [width_zero bound]; simp [picked,windows]
  | succ w ih =>
    by_cases live : (A \ B).Nonempty
    · obtain ⟨y,hy,last⟩ := exists_min_image (A \ B) Prod.fst live
      obtain ⟨ya,yb⟩ := mem_sdiff.mp hy
      obtain ⟨s,hs,yr⟩ := cover y ya
      let R := P.reach u s
      have sub : R ⊆ A := closedA _ hs
      have first : P.picked J (R \ B) ≤ windows b (w+1) :=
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
      change P.picked J (A \ (B ∪ R)) + 1 ≤ windows (b+1) w at rest
      have decomp : A \ B = (R \ B) ∪ (A \ (B ∪ R)) := by
        ext x
        have one : x ∈ R → x ∈ A := fun h => sub h
        simp only [mem_sdiff,mem_union]
        tauto
      have split : P.picked J (A \ B) ≤ P.picked J (R \ B) + P.picked J (A \ (B ∪ R)) := by
        unfold picked
        rw [decomp,filter_union]
        exact card_union_le _ _
      rw [windows_step]
      omega
    · rw [not_nonempty_iff_eq_empty.mp live]
      simp only [picked,filter_empty,card_empty,zero_add,windows]
      exact Nat.choose_pos (by omega)

theorem separated_aux (d : ℕ)
    (apart : ∀ x ∈ J, ∀ y ∈ J, x.1 < y.1 + d → y.1 < x.1 + d → x = y)
    (b : ℕ) (t : ℕ) (s : S) (B : Finset (Node S)) (w : ℕ)
    (hb : P.closed B) (depth : P.depth t s ≤ d) (runs : P.blocks t s ≤ b)
    (bound : thin (P.reach t s \ B) w) :
    P.picked J (P.reach t s \ B) ≤ windows b w := by
  induction b generalizing t s B w with
  | zero =>
    unfold picked
    rw [filter_eq_empty_iff.mpr,card_empty]
    · exact Nat.zero_le _
    intro x hx h
    have small := (P.below_cost (mem_sdiff.mp hx).1).1
    have pos : 0 < P.blocks x.1 x.2 := P.blocks_pos h.2
    omega
  | succ b prior =>
    induction t generalizing s with
    | zero =>
      unfold picked
      rw [filter_eq_empty_iff.mpr,card_empty]
      · exact Nat.zero_le _
      intro x hx
      have h := P.below (mem_sdiff.mp hx).1
      simp [marked, Nat.eq_zero_of_le_zero h]
    | succ t strip =>
      by_cases test : P.marked (t+1,s)
      · let u := t+1-d
        let A := (P.reach (t+1) s).filter (fun y => y.1 ≤ u)
        have closedA : P.closed A := by
          intro x hx y hy
          obtain ⟨r,le⟩ := mem_filter.mp hx
          exact mem_filter.mpr ⟨P.closed_reach _ _ _ r hy,(P.below hy).trans le⟩
        have cover : ∀ x ∈ A, ∃ z, (u,z) ∈ A ∧ x ∈ P.reach u z := by
          intro x hx
          obtain ⟨r,le⟩ := mem_filter.mp hx
          obtain ⟨z,pre,post⟩ := P.at_layer r le (Nat.sub_le _ _)
          exact ⟨z,mem_filter.mpr ⟨pre,le_rfl⟩,post⟩
        have back : P.picked J (A \ B) + 1 ≤ windows (b+1) w := by
          refine P.separated_fan J closedA cover ?_ B w hb
            (thin_sub bound (sdiff_subset_sdiff (filter_subset _ _) Subset.rfl))
          intro z hz Y v hy th
          have r := (mem_filter.mp hz).1
          have dep : P.depth u z ≤ d := (P.below_cost r).2.trans depth
          have block : P.blocks u z ≤ b := by
            by_cases empty : u = 0
            · simp [empty,blocks]
            have gap : u + P.depth (t+1) s ≤ t+1 := by unfold u at *; omega
            have drop : P.blocks u z < P.blocks (t+1) s := P.block_drop test r gap
            omega
          exact prior u z Y v hy dep block th
        let F := (P.reach (t+1) s \ B).filter (fun y => u < y.1 ∧ y ∈ J)
        have head : F.card ≤ 1 := by
          apply Finset.card_le_one.mpr
          intro x hx y hy
          obtain ⟨hx,hlo,hj⟩ := mem_filter.mp hx
          obtain ⟨hy,klo,kj⟩ := mem_filter.mp hy
          have hhi := P.below (mem_sdiff.mp hx).1
          have khi := P.below (mem_sdiff.mp hy).1
          exact apart x hj y kj (by unfold u at *; omega) (by unfold u at *; omega)
        have split : P.picked J (P.reach (t+1) s \ B) ≤ F.card + P.picked J (A \ B) := by
          unfold picked
          refine (card_le_card ?_).trans (card_union_le F _)
          intro y hy
          obtain ⟨hy,hmark⟩ := mem_filter.mp hy
          rcases lt_or_ge u y.1 with a | a
          · exact mem_union_left _ (mem_filter.mpr ⟨hy,a,hmark.1⟩)
          · obtain ⟨hr,out⟩ := mem_sdiff.mp hy
            exact mem_union_right _ (mem_filter.mpr
              ⟨mem_sdiff.mpr ⟨mem_filter.mpr ⟨hr,a⟩,out⟩,hmark⟩)
        omega
      · let z := P.edge (t+1) s false
        have ask : ¬(P.ask (t+1) s).isSome := by simpa [marked] using test
        have eq : P.edge (t+1) s true = z := by simp [edge,z,ask]
        have step : P.reach (t+1) s = insert (t+1,s) (P.reach t z) := by
          rw [reach,eq]; exact congrArg _ (union_idempotent _)
        have sub : P.reach t z ⊆ P.reach (t+1) s := by rw [step]; exact subset_insert _ _
        have dep : P.depth t z ≤ d := (Nat.le_add_left _ _).trans
          ((P.branch_depth t s false).trans depth)
        have parts : P.blocks t z ≤ b+1 := (Nat.le_add_left _ _).trans
          ((P.branch_blocks t s false).trans runs)
        have down := strip z dep parts (thin_sub bound (sdiff_subset_sdiff sub Subset.rfl))
        apply le_trans _ down
        unfold picked
        apply card_le_card
        intro x hx
        obtain ⟨hx,m⟩ := mem_filter.mp hx
        obtain ⟨hx,out⟩ := mem_sdiff.mp hx
        rw [step,mem_insert] at hx
        exact mem_filter.mpr ⟨mem_sdiff.mpr
          ⟨hx.resolve_left (by rintro rfl; exact test m.2),out⟩,m⟩

theorem separated_count [Fintype S] {d b t : ℕ} {s : S}
    (apart : ∀ x ∈ J, ∀ y ∈ J, x.1 < y.1 + d → y.1 < x.1 + d → x = y)
    (inside : ∀ x ∈ J, x ∈ P.reach t s ∧ P.marked x)
    (depth : P.depth t s ≤ d) (runs : P.blocks t s ≤ b+1) :
    J.card ≤ (Fintype.card S + b).choose (Fintype.card S) := by
  have bound : thin (P.reach t s \ ∅) (Fintype.card S) := by
    intro k
    rw [← card_univ]
    refine card_le_card_of_injOn Prod.snd (fun _ _ => mem_univ _) ?_
    intro x hx y hy eq
    exact Prod.ext ((mem_filter.mp hx).2.trans (mem_filter.mp hy).2.symm) eq
  have h := P.separated_aux J d apart (b+1) t s ∅ _ (by simp [closed]) depth runs bound
  apply le_trans _ h
  unfold picked
  apply card_le_card
  intro x hx
  exact mem_filter.mpr ⟨mem_sdiff.mpr ⟨(inside x hx).1,by simp⟩,hx,(inside x hx).2⟩

#print axioms separated_count
end Plan
end Adaptive
