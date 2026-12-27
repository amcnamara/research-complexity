import Fan
import Report

/-!
Charge the first window of layers directly and use the common-layer
bound below it. Any initial deterministic chain costs no tests.
-/

namespace Adaptive.Plan
open Finset
variable {n : ℕ} {S : Type} [DecidableEq S] (P : Plan n S)

theorem window_card {A : Finset (Node S)} {u t w : ℕ} (bound : thin A w)
    (low : ∀ x ∈ A, u < x.1) (high : ∀ x ∈ A, x.1 ≤ t) :
    A.card ≤ (t-u)*w := by
  induction t generalizing A with
  | zero =>
    suffices A = ∅ by simp [this]
    apply not_nonempty_iff_eq_empty.mp
    rintro ⟨x,hx⟩
    have := low _ hx
    have := high _ hx
    omega
  | succ t ih =>
    by_cases live : A.Nonempty
    · obtain ⟨x,hx⟩ := live
      have lt := low _ hx
      have le := high _ hx
      let f (y : Node S) := y.1 = t+1
      have rest : (A.filter (fun y => ¬ f y)).card ≤ (t-u)*w := by
        apply ih (thin_sub bound (filter_subset _ _))
        · exact fun y hy => low _ (mem_filter.mp hy).1
        · intro y hy
          obtain ⟨a,b⟩ := mem_filter.mp hy
          exact Nat.le_of_lt_succ (lt_of_le_of_ne (high _ a) b)
      have top : (A.filter f).card ≤ w := bound (t+1)
      have h : A.card ≤ (A.filter f).card + (A.filter (fun y => ¬ f y)).card := by
        refine (card_le_card ?_).trans (card_union_le _ _)
        intro y hy
        by_cases e : f y
        · exact mem_union_left _ (mem_filter.mpr ⟨hy,e⟩)
        · exact mem_union_right _ (mem_filter.mpr ⟨hy,e⟩)
      rw [show t+1-u=t-u+1 by omega,Nat.succ_mul]
      omega
    · simp [not_nonempty_iff_eq_empty.mp live]

theorem window_aux (d b : ℕ) (t : ℕ) (s : S) (B : Finset (Node S)) (w : ℕ)
    (hb : P.closed B) (depth : P.depth t s ≤ d) (runs : P.blocks t s ≤ b)
    (bound : thin (P.reach t s \ B) w) :
    P.cost (P.reach t s \ B) ≤ capacity d b w := by
  induction b generalizing t s B w with
  | zero =>
    unfold cost
    rw [filter_eq_empty_iff.mpr,card_empty]
    · exact Nat.zero_le _
    intro x hx h
    have small := (P.below_cost (mem_sdiff.mp hx).1).1
    have pos : 0 < P.blocks x.1 x.2 := P.blocks_pos h
    omega
  | succ b prior =>
    induction t generalizing s with
    | zero =>
      unfold cost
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
        have back : P.cost (A \ B) + d*w ≤ capacity d (b+1) w := by
          refine P.fan closedA cover ?_ B w hb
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
        let F := (P.reach (t+1) s \ B).filter (fun y => u < y.1)
        have head : F.card ≤ d*w := by
          have h : F.card ≤ (t+1-u)*w := window_card (thin_sub bound (filter_subset _ _))
            (fun _ hx => (mem_filter.mp hx).2)
            (fun _ hx => P.below (mem_sdiff.mp (mem_filter.mp hx).1).1)
          exact h.trans (Nat.mul_le_mul_right _ (by unfold u; omega))
        have split : P.cost (P.reach (t+1) s \ B) ≤ F.card + P.cost (A \ B) := by
          unfold cost
          refine (card_le_card ?_).trans (card_union_le F _)
          intro y hy
          obtain ⟨hy,hmark⟩ := mem_filter.mp hy
          rcases lt_or_ge u y.1 with a | a
          · exact mem_union_left _ (mem_filter.mpr ⟨hy,a⟩)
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
        unfold cost
        apply card_le_card
        intro x hx
        obtain ⟨hx,m⟩ := mem_filter.mp hx
        obtain ⟨hx,out⟩ := mem_sdiff.mp hx
        rw [step,mem_insert] at hx
        exact mem_filter.mpr ⟨mem_sdiff.mpr
          ⟨hx.resolve_left (by rintro rfl; exact test m),out⟩,m⟩

theorem window_count [Fintype S] {d b t : ℕ} {s : S} (depth : P.depth t s ≤ d)
    (runs : P.blocks t s ≤ b) :
    (P.tests t s).card ≤ capacity d b (Fintype.card S) := by
  have bound : thin (P.reach t s \ ∅) (Fintype.card S) := by
    intro k
    rw [← card_univ]
    refine card_le_card_of_injOn Prod.snd (fun _ _ => mem_univ _) ?_
    intro x hx y hy eq
    exact Prod.ext ((mem_filter.mp hx).2.trans (mem_filter.mp hy).2.symm) eq
  simpa [cost,tests] using P.window_aux d b t s ∅ _ (by simp [closed]) depth runs bound

#print axioms window_count
end Adaptive.Plan
