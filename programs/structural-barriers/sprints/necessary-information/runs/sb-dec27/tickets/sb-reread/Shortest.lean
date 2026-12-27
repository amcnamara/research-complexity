import Report

/-!
Bound the number of address tests on paths with consistent replies.
The fixed-table graph can have long inconsistent paths. For counting
only, keep all shortest prefixes with room for another test. An extra
dead vertex per layer handles deleted edges and is excluded from the
width calculation using the parent's closed-set lemma.
-/

namespace Adaptive.Plan
open Finset

variable {n : ℕ} {S : Type} (P : Plan n S) (T : ℕ) (start : S)

def charge (t : ℕ) (s : S) := if (P.ask t s).isSome then 1 else 0

/-- Prefixes in the graph need not be consistent. Time counts down. -/
inductive Prefix : ℕ → S → ℕ → Prop
  | init : Prefix T start 0
  | step {t s c} (pre : Prefix (t+1) s c) (b : Bool) :
      Prefix t (P.edge (t+1) s b) (c + P.charge (t+1) s)

noncomputable section
open scoped Classical

def dist (t : ℕ) (s : S) : ℕ :=
  if h : ∃ c, P.Prefix T start t s c then Nat.find h else 0

theorem cheapest {t : ℕ} {s : S} {c : ℕ} (h : P.Prefix T start t s c) :
    P.Prefix T start t s (P.dist T start t s) ∧ P.dist T start t s ≤ c := by
  have hex : ∃ d, P.Prefix T start t s d := ⟨c,h⟩
  rw [dist,dif_pos hex]
  exact ⟨Nat.find_spec hex,Nat.find_min' hex h⟩

variable (D : ℕ)

/-- A dummy destination absorbs a discarded edge. The test at a vertex
is retained even if every outgoing edge there will be discarded. -/
def cut : Plan n (Option S) where
  ask t x := x.bind fun s => if P.dist T start t s < D then P.ask t s else none
  go t x b := x.bind fun s =>
    let z := P.go t s b
    if P.dist T start t s < D ∧
        P.dist T start (t-1) z = P.dist T start t s + P.charge t s
    then some z else none

theorem cut_edge (t : ℕ) (s : S) (b : Bool) :
    (P.cut T start D).edge (t+1) (some s) b =
    if P.dist T start (t+1) s < D ∧
        P.dist T start t (P.edge (t+1) s b) =
          P.dist T start (t+1) s + P.charge (t+1) s
    then some (P.edge (t+1) s b) else none := by
  by_cases e : P.dist T start (t+1) s < D <;> simp [edge,cut,e]

theorem dummy_depth (t : ℕ) : (P.cut T start D).depth t none = 0 := by
  induction t with
  | zero => rfl
  | succ t ih => rw [depth]; simp [edge,cut] at ih ⊢; exact ih

/-- Distance pays for all the marks that the counting graph permits. -/
theorem depth_left {t : ℕ} {s : S} (h : P.dist T start t s ≤ D) :
    (P.cut T start D).depth t (some s) + P.dist T start t s ≤ D := by
  induction t generalizing s with
  | zero => rw [depth,zero_add]; exact h
  | succ t ih =>
    let Q := P.cut T start D
    have child (b : Bool) :
        Q.depth t (Q.edge (t+1) (some s) b) + Q.charge (t+1) (some s) +
          P.dist T start (t+1) s ≤ D := by
      rw [show Q.edge (t+1) (some s) b = _ from P.cut_edge T start D t s b]
      by_cases live : P.dist T start (t+1) s < D
      · have same : Q.charge (t+1) (some s) = P.charge (t+1) s := by
          simp [Q,cut,charge,live]
        rw [same]
        have bit : P.charge (t+1) s ≤ 1 := by unfold charge; split <;> omega
        split
        · rename_i keep
          have small : P.dist T start t (P.edge (t+1) s b) ≤ D := by omega
          have sub := ih small
          unfold Q
          omega
        · rw [show Q.depth t none = 0 from P.dummy_depth T start D t]
          omega
      · rw [if_neg (fun k => live k.1)]
        have stale : Q.charge (t+1) (some s) = 0 := by simp [Q,cut,charge,live]
        rw [stale,show Q.depth t none = 0 from P.dummy_depth T start D t]
        omega
    change Q.depth (t+1) (some s) + _ ≤ D
    rw [depth]
    have l := child false
    have r := child true
    unfold charge at l r
    omega

variable [DecidableEq S]

theorem child_reach {t : ℕ} {s : S} (r : (t+1,s) ∈ P.reach T start) (b : Bool) :
    (t,P.edge (t+1) s b) ∈ P.reach T start := by
  apply P.closed_reach T start _ r
  change _ ∈ P.reach (t+1) s
  rw [reach]
  apply mem_insert_of_mem
  cases b
  · exact mem_union_left _ (P.root _ _)
  · exact mem_union_right _ (P.root _ _)

theorem keep_min {t : ℕ} {s : S} {c : ℕ} (h : P.Prefix T start t s c)
    (eq : P.dist T start t s = c) (left : c < D) :
    (t,some s) ∈ (P.cut T start D).reach T (some start) := by
  induction h with
  | init => exact (P.cut T start D).root _ _
  | @step t s c pre b ih =>
    obtain ⟨best,le⟩ := P.cheapest T start pre
    have bound := (P.cheapest T start (best.step b)).2
    have pe : P.dist T start (t+1) s = c := by omega
    have parent := ih pe (by omega)
    have child := (P.cut T start D).child_reach T (some start) parent b
    rw [P.cut_edge, if_pos ⟨by omega,by omega⟩] at child
    exact child

theorem keep_short {t : ℕ} {s : S} {c : ℕ} (h : P.Prefix T start t s c) (left : c < D) :
    (t,some s) ∈ (P.cut T start D).reach T (some start) := by
  obtain ⟨best,le⟩ := P.cheapest T start h
  exact P.keep_min T start D best rfl (le.trans_lt left)

theorem dummy (T' t : ℕ) (s : Option S) :
    (t,s) ∈ (P.cut T start D).reach T' none ↔ t ≤ T' ∧ s = none := by
  induction T' with
  | zero => simp [reach]
  | succ k ih =>
    let Q := P.cut T start D
    have edge0 (b : Bool) : Q.edge (k+1) none b = none := rfl
    change (t,s) ∈ Q.reach (k+1) none ↔ _
    rw [reach,edge0,edge0,union_idempotent,mem_insert,Prod.mk.injEq]
    change (t,s) ∈ Q.reach k none ↔ _ at ih
    rw [ih]
    by_cases eq : s = none
    · simp only [eq,and_true]
      omega
    · simp [eq]

def retained : Finset (Node (Option S)) :=
  let Q := P.cut T start D
  Q.reach T (some start) \ Q.reach T none

theorem retained_width [Fintype S] : thin (P.retained T start D) (Fintype.card S) := by
  intro k
  rw [← card_univ]
  let f (x : Node (Option S)) := x.2.getD start
  refine card_le_card_of_injOn f (fun _ _ => mem_univ _) ?_
  have ne (x : Node (Option S)) (hx : x ∈ P.retained T start D) : x.2 ≠ none := by
    obtain ⟨h,out⟩ := mem_sdiff.mp hx
    exact fun e => out ((P.dummy T start D T x.1 x.2).mpr
      ⟨(P.cut T start D).below h,e⟩)
  intro x hx y hy eq
  obtain ⟨xl,xk⟩ := mem_filter.mp hx
  obtain ⟨yl,yk⟩ := mem_filter.mp hy
  apply Prod.ext (xk.trans yk.symm)
  have nx := ne x xl
  have ny := ne y yl
  cases h : x.2 <;> cases j : y.2 <;> simp [f,h,j] at eq nx ny ⊢
  exact eq

def shortTests : Finset (Node S) :=
  let Q := P.cut T start D
  ((P.retained T start D).filter fun x => Q.marked x).image (fun x => (x.1,x.2.getD start))

theorem short_count [Fintype S] : (P.shortTests T start D).card ≤ slots D (Fintype.card S) := by
  have zero := (P.cheapest T start (Prefix.init (P := P))).2
  let Q := P.cut T start D
  have depth : Q.depth T (some start) ≤ D :=
    (Nat.le_add_right _ _).trans (P.depth_left T start D (zero.trans (Nat.zero_le D)))
  refine card_image_le.trans ?_
  exact Q.count_aux T (some start) (Q.reach T none) D _ (Q.closed_reach T none)
    depth (P.retained_width T start D)

/-- This holds for every cheap prefix, including when its final
edge is absent from the counting graph. -/
theorem short_mem {t : ℕ} {s : S} {c : ℕ} (h : P.Prefix T start (t+1) s c)
    (left : c < D) (test : (P.ask (t+1) s).isSome) :
    (t+1,s) ∈ P.shortTests T start D := by
  have small := (P.cheapest T start h).2.trans_lt left
  refine mem_image.mpr ⟨(t+1,some s),mem_filter.mpr ⟨?_,?_⟩,rfl⟩
  · exact mem_sdiff.mpr ⟨P.keep_short T start D h left, by rw [P.dummy]; simp⟩
  · simp [marked,cut,small,test]

#print axioms short_count
#print axioms short_mem
end
end Adaptive.Plan
