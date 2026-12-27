import Mathlib.Data.Nat.Choose.Sum
import Mathlib.Data.Fintype.Card

/-!
After fixing a table, one layer is either a deterministic step or a
test of an address coordinate. The first component of a node counts
remaining layers. All paths, including ones that answer copies
differently, are counted. There is no correctness hypothesis here.
-/

namespace Adaptive
open Finset

def leaves (d w : ℕ) := ∑ j ∈ range w, d.choose j
def slots (d w : ℕ) := d * leaves d w

theorem pascal (d w : ℕ) :
    leaves (d+1) (w+1) = leaves d (w+1) + leaves d w := by
  unfold leaves
  rw [sum_range_succ', sum_range_succ' (Nat.choose d)]
  simp only [Nat.choose_succ_succ, Nat.choose_zero_right, sum_add_distrib]
  rw [Nat.add_comm (∑ x ∈ range w, d.choose x), Nat.add_right_comm]

theorem leaves_pos (d w : ℕ) : 1 ≤ leaves d (w+1) := by
  unfold leaves
  rw [sum_range_succ', Nat.choose_zero_right]
  omega

theorem split_cost (d w : ℕ) :
    slots d (w+1) + slots d w + 1 ≤ slots (d+1) (w+1) := by
  unfold slots
  rw [pascal, Nat.add_mul, Nat.mul_add, Nat.one_mul]
  have h := leaves_pos d w
  omega

structure Plan (n : ℕ) (S : Type) where
  ask : ℕ → S → Option (Fin n)
  go : ℕ → S → Bool → S

abbrev Node (S : Type) := ℕ × S

variable {n : ℕ} {S : Type} [DecidableEq S]

namespace Plan
variable (P : Plan n S)

def edge (t : ℕ) (s : S) (b : Bool) : S :=
  P.go t s (if (P.ask t s).isSome then b else false)

def depth : ℕ → S → ℕ
  | 0, _ => 0
  | t+1, s =>
    (if (P.ask (t+1) s).isSome then 1 else 0) +
    max (depth t (P.edge (t+1) s false)) (depth t (P.edge (t+1) s true))

def reach : ℕ → S → Finset (Node S)
  | 0, s => {(0,s)}
  | t+1, s => insert (t+1,s)
      (reach t (P.edge (t+1) s false) ∪ reach t (P.edge (t+1) s true))

def marked (x : Node S) : Bool := (0 < x.1) && (P.ask x.1 x.2).isSome

def closed (B : Finset (Node S)) : Prop :=
  ∀ x ∈ B, P.reach x.1 x.2 ⊆ B

theorem root (t : ℕ) (s : S) : (t,s) ∈ P.reach t s := by
  cases t <;> simp [reach]

theorem below {x : Node S} {t : ℕ} {s : S} (h : x ∈ P.reach t s) : x.1 ≤ t := by
  induction t generalizing s with
  | zero => simp [reach] at h; simp [h]
  | succ t ih =>
    rw [reach, mem_insert, mem_union] at h
    rcases h with rfl | l | r
    · exact le_rfl
    · exact Nat.le_succ_of_le (ih l)
    · exact Nat.le_succ_of_le (ih r)

theorem closed_reach (t : ℕ) (s : S) : P.closed (P.reach t s) := by
  induction t generalizing s with
  | zero =>
    intro x h
    simp [reach] at h
    simp [h, reach]
  | succ t ih =>
    intro x h
    rw [reach, mem_insert, mem_union] at h
    rcases h with rfl | l | r
    · exact Subset.rfl
    · rw [reach]
      exact (ih _ _ l).trans (subset_union_left.trans (subset_insert _ _))
    · rw [reach]
      exact (ih _ _ r).trans (subset_union_right.trans (subset_insert _ _))

theorem closed_union {A B : Finset (Node S)} (ha : P.closed A) (hb : P.closed B) :
    P.closed (A ∪ B) := by
  intro x hx
  rcases mem_union.mp hx with l | r
  · exact (ha x l).trans subset_union_left
  · exact (hb x r).trans subset_union_right

/-- A path to a surviving vertex has a surviving ancestor at every
intermediate layer when the excluded vertices are closed under descent. -/
theorem no_gap {B : Finset (Node S)} (hb : P.closed B) {t : ℕ} {s : S} {x : Node S}
    (hx : x ∈ P.reach t s \ B) {u : ℕ} (lo : x.1 ≤ u) (hi : u ≤ t) :
    ∃ y ∈ P.reach t s \ B, y.1 = u := by
  induction t generalizing s with
  | zero => exact ⟨x, hx, by omega⟩
  | succ t ih =>
    obtain ⟨h,out⟩ := mem_sdiff.mp hx
    by_cases hu : u = t+1
    · have live : (t+1,s) ∉ B := fun inside => out (hb _ inside h)
      exact ⟨(t+1,s), mem_sdiff.mpr ⟨P.root _ _,live⟩,hu.symm⟩
    have hut : u ≤ t := by omega
    rw [reach,mem_insert,mem_union] at h
    rcases h with rfl | l | r
    · simp at lo; omega
    · obtain ⟨y,hy,ey⟩ := ih (mem_sdiff.mpr ⟨l,out⟩) hut
      obtain ⟨hy1,hy2⟩ := mem_sdiff.mp hy
      exact ⟨y,mem_sdiff.mpr ⟨by rw [reach]; exact mem_insert_of_mem (mem_union_left _ hy1),
        hy2⟩,ey⟩
    · obtain ⟨y,hy,ey⟩ := ih (mem_sdiff.mpr ⟨r,out⟩) hut
      obtain ⟨hy1,hy2⟩ := mem_sdiff.mp hy
      exact ⟨y,mem_sdiff.mpr ⟨by rw [reach]; exact mem_insert_of_mem (mem_union_right _ hy1),
        hy2⟩,ey⟩

def thin (A : Finset (Node S)) (w : ℕ) : Prop :=
  ∀ k : ℕ, (A.filter (fun x => x.1 = k)).card ≤ w

omit [DecidableEq S] in
theorem thin_sub {A B : Finset (Node S)} {w : ℕ} (h : thin A w) (sub : B ⊆ A) :
    thin B w := fun k => (card_le_card (filter_subset_filter _ sub)).trans (h k)

def lasts (A B : Finset (Node S)) : Prop :=
  ∀ y ∈ B, ∃ x ∈ A, x.1 ≤ y.1

omit [DecidableEq S] in
theorem one_lasts (A B : Finset (Node S)) : lasts A B ∨ lasts B A := by
  by_cases h : lasts A B
  · exact .inl h
  right
  unfold lasts at h
  push_neg at h
  obtain ⟨b,hb,lt⟩ := h
  exact fun a ha => ⟨b,hb,(lt a ha).le⟩

/-- Give all shared descendants to the branch reaching furthest. Every
nonempty layer of the remaining branch loses at least one slot. -/
theorem spare {t w : ℕ} {l r : S} {B : Finset (Node S)} (hb : P.closed B)
    (ends : lasts (P.reach t l \ B) (P.reach t r \ B))
    (bound : thin ((P.reach t l ∪ P.reach t r) \ B) (w+1)) :
    thin (P.reach t r \ (B ∪ P.reach t l)) w := by
  intro k
  let C := P.reach t r \ (B ∪ P.reach t l)
  let A := (P.reach t l ∪ P.reach t r) \ B
  let same (x : Node S) := x.1 = k
  have sub : C ⊆ A := by
    intro x hx
    simp only [C,A,mem_sdiff,mem_union,not_or] at *
    exact ⟨.inr hx.1,hx.2.1⟩
  change (C.filter same).card ≤ w
  by_cases e : (C.filter same).Nonempty
  · obtain ⟨y,hy⟩ := e
    obtain ⟨hy,ey⟩ := mem_filter.mp hy
    obtain ⟨yr,out⟩ := mem_sdiff.mp hy
    have yb : y ∉ B := fun h => out (mem_union_left _ h)
    obtain ⟨x,hx,le⟩ := ends y (mem_sdiff.mpr ⟨yr,yb⟩)
    obtain ⟨z,hz,ez⟩ := P.no_gap hb hx le (P.below yr)
    obtain ⟨zl,zb⟩ := mem_sdiff.mp hz
    have strict : C.filter same ⊂ A.filter same := by
      refine (ssubset_iff_of_subset (filter_subset_filter same sub)).mpr ⟨z,?_,?_⟩
      · exact mem_filter.mpr ⟨mem_sdiff.mpr ⟨mem_union_left _ zl,zb⟩, ez.trans ey⟩
      · intro h
        exact (mem_sdiff.mp (mem_filter.mp h).1).2 (mem_union_right _ zl)
    exact Nat.le_of_lt_succ ((card_lt_card strict).trans_le (bound k))
  · rw [not_nonempty_iff_eq_empty.mp e, card_empty]
    exact Nat.zero_le _

def cost (A : Finset (Node S)) : ℕ := (A.filter (fun x => P.marked x)).card

theorem split_bound {t d w : ℕ} {l r : S} {B : Finset (Node S)}
    (ih : ∀ (s : S) (A : Finset (Node S)) (v : ℕ), P.closed A → P.depth t s ≤ d →
      thin (P.reach t s \ A) v → P.cost (P.reach t s \ A) ≤ slots d v)
    (hb : P.closed B) (hl : P.depth t l ≤ d) (hr : P.depth t r ≤ d)
    (ends : lasts (P.reach t l \ B) (P.reach t r \ B))
    (bound : thin ((P.reach t l ∪ P.reach t r) \ B) (w+1)) :
    P.cost ((P.reach t l ∪ P.reach t r) \ B) ≤ slots d (w+1) + slots d w := by
  have a := ih l B (w+1) hb hl (thin_sub bound (sdiff_subset_sdiff subset_union_left Subset.rfl))
  have b := ih r _ w (P.closed_union hb (P.closed_reach t l)) hr (P.spare hb ends bound)
  have e : (P.reach t l ∪ P.reach t r) \ B =
      (P.reach t l \ B) ∪ (P.reach t r \ (B ∪ P.reach t l)) := by
    ext x
    simp only [mem_union,mem_sdiff]
    tauto
  unfold cost at *
  rw [e,filter_union]
  exact (card_union_le _ _).trans (Nat.add_le_add a b)

/-- Count distinct reachable tests, allowing completely arbitrary
merges. The excluded set models vertices already counted elsewhere. -/
theorem count_aux (t : ℕ) (s : S) (B : Finset (Node S)) (d w : ℕ) (hb : P.closed B)
    (dep : P.depth t s ≤ d) (bound : thin (P.reach t s \ B) w) :
    P.cost (P.reach t s \ B) ≤ slots d w := by
  induction t generalizing s B d w with
  | zero =>
    unfold cost
    rw [filter_eq_empty_iff.mpr, card_empty]
    · exact Nat.zero_le _
    intro x hx
    have h := P.below (mem_sdiff.mp hx).1
    simp [marked, Nat.eq_zero_of_le_zero h]
  | succ t ih =>
    by_cases done : (t+1,s) ∈ B
    · rw [sdiff_eq_empty_iff_subset.mpr (hb _ done)]
      simp [cost]
    let l := P.edge (t+1) s false
    let r := P.edge (t+1) s true
    let C := (P.reach t l ∪ P.reach t r) \ B
    have eq : P.reach (t+1) s \ B = insert (t+1,s) C := by
      ext x
      simp only [reach,mem_sdiff,mem_insert,C,l,r]
      by_cases h : x = (t+1,s)
      · simp [h,done]
      · simp [h]
    rw [eq] at bound ⊢
    have bc : thin C w := thin_sub bound (subset_insert _ _)
    have pos : 0 < w := by
      apply lt_of_lt_of_le _ (bound (t+1))
      exact card_pos.mpr ⟨(t+1,s),mem_filter.mpr ⟨mem_insert_self _ _,rfl⟩⟩
    rw [depth] at dep
    by_cases ask : (P.ask (t+1) s).isSome = true
    · rw [if_pos ask] at dep
      cases d with
      | zero => omega
      | succ d =>
        cases w with
        | zero => omega
        | succ w =>
          have dl : P.depth t l ≤ d := by unfold l; omega
          have dr : P.depth t r ≤ d := by unfold r; omega
          have step := fun s B w => ih s B d w
          have main : P.cost C ≤ slots d (w+1) + slots d w := by
            rcases one_lasts (P.reach t l \ B) (P.reach t r \ B) with a | b
            · exact P.split_bound step hb dl dr a bc
            · unfold C at bc ⊢
              rw [union_comm] at bc ⊢
              exact P.split_bound step hb dr dl b bc
          unfold cost
          rw [filter_insert,if_pos (show P.marked (t+1,s) = true by simp [marked,ask])]
          exact (card_insert_le _ _).trans ((Nat.add_le_add_right main 1).trans (split_cost d w))
    · rw [if_neg ask] at dep
      have same : r = l := by simp [r,l,edge,ask]
      have cl : C = P.reach t l \ B := by simp [C,same]
      have dl : P.depth t l ≤ d := by unfold l; omega
      rw [cl] at bc
      unfold cost
      rw [filter_insert,if_neg (show ¬ P.marked (t+1,s) = true by simp [marked,ask]),cl]
      exact ih _ B d w hb dl bc

def tests (t : ℕ) (s : S) := (P.reach t s).filter (fun x => P.marked x)

/-- This bound is independent of the length of the unary stretches. -/
theorem count [Fintype S] {t d : ℕ} {s : S} (dep : P.depth t s ≤ d) :
    (P.tests t s).card ≤ slots d (Fintype.card S) := by
  have bound : thin (P.reach t s \ ∅) (Fintype.card S) := by
    intro k
    rw [← card_univ]
    refine card_le_card_of_injOn Prod.snd (fun _ _ => mem_univ _) ?_
    intro x hx y hy eq
    exact Prod.ext ((mem_filter.mp hx).2.trans (mem_filter.mp hy).2.symm) eq
  have h := P.count_aux t s ∅ d _ (by simp [closed]) dep bound
  simpa [cost,tests] using h

#print axioms count
end Plan
end Adaptive
