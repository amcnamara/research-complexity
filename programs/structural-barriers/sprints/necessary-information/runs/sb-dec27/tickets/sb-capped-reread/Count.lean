import Weighted
import IntervalCover
import Window

/-!
The pruned graph permits two counts from the read-once argument.
They apply even when the test vertices survived on mutually incompatible
inputs. Remove the dummy chain as a closed set, as in Shortest.lean.
-/

namespace Adaptive
open Finset

def allowance (D k : ℕ) := D * (k+1)
def rows (D k w : ℕ) := allowance D k * (w+(k+1)).choose (k+1)

namespace Plan
noncomputable section
variable {n : ℕ} {S : Type} (P : Plan n S) (T : ℕ) (start : S) (D k : ℕ)

abbrev bounded := P.prune T start D (allowance D k)

theorem budgets (hD : 0 < D) :
    let Q := P.bounded T start D k
    Q.depth T (some start) ≤ allowance D k ∧ Q.blocks T (some start) ≤ k+1 := by
  have init : P.best T start D T start < allowance D k := by
    rw [P.root_price]
    exact Nat.mul_pos hD (Nat.succ_pos k)
  obtain ⟨probes,runs⟩ := P.remaining T start D _ init
  rw [P.root_price,Nat.add_zero] at runs probes
  refine ⟨probes,?_⟩
  rw [allowance,← Nat.mul_succ] at runs
  exact Nat.le_of_lt_succ (Nat.lt_of_mul_lt_mul_left runs)

variable [DecidableEq S]

def alive : Finset (Node (Option S)) :=
  let Q := P.bounded T start D k
  Q.reach T (some start) \ Q.reach T none

theorem dead (u t : ℕ) (s : Option S) :
    (t,s) ∈ (P.bounded T start D k).reach u none ↔ t ≤ u ∧ s = none := by
  induction u with
  | zero => simp [reach]
  | succ u ih =>
    let Q := P.bounded T start D k
    have edge0 (b : Bool) : Q.edge (u+1) none b = none := rfl
    change (t,s) ∈ Q.reach (u+1) none ↔ _
    rw [reach,edge0,edge0,union_idempotent,mem_insert,Prod.mk.injEq]
    change (t,s) ∈ Q.reach u none ↔ _ at ih
    rw [ih]
    by_cases eq : s = none
    · simp only [eq,and_true]
      omega
    · simp [eq]

theorem layer [Fintype S] : thin (P.alive T start D k) (Fintype.card S) := by
  intro t
  rw [← card_univ]
  let f (x : Node (Option S)) := x.2.getD start
  refine card_le_card_of_injOn f (fun _ _ => mem_univ _) ?_
  have ne (x : Node (Option S)) (hx : x ∈ P.alive T start D k) : x.2 ≠ none := by
    obtain ⟨h,out⟩ := mem_sdiff.mp hx
    exact fun e => out ((P.dead T start D k T x.1 x.2).mpr
      ⟨(P.bounded T start D k).below h,e⟩)
  intro x hx y hy eq
  obtain ⟨xl,xk⟩ := mem_filter.mp hx
  obtain ⟨yl,yk⟩ := mem_filter.mp hy
  apply Prod.ext (xk.trans yk.symm)
  have nx := ne x xl
  have ny := ne y yl
  cases h : x.2 <;> cases j : y.2 <;> simp [f,h,j] at eq nx ny ⊢
  exact eq

def chosen : Finset (Node S) :=
  let Q := P.bounded T start D k
  ((P.alive T start D k).filter fun x => Q.marked x).image (fun x => (x.1,x.2.getD start))

theorem chosen_mem {t : ℕ} {s : S} {c : ℕ} (pre : P.Walk T start D (t+1) s c)
    (left : c < allowance D k) (test : (P.ask (t+1) s).isSome) :
    (t+1,s) ∈ P.chosen T start D k := by
  refine mem_image.mpr ⟨(t+1,some s),mem_filter.mpr ⟨?_,?_⟩,rfl⟩
  · exact mem_sdiff.mpr ⟨P.keep_cheap T start D _ pre left,by rw [P.dead]; simp⟩
  · simp [marked,bounded,prune,test]

variable [Fintype S]

theorem chosen_count (hD : 0 < D) :
    (P.chosen T start D k).card ≤ rows D k (Fintype.card S) := by
  let Q := P.bounded T start D k
  obtain ⟨dep,blk⟩ := P.budgets T start D k hD
  refine card_image_le.trans ?_
  exact (Q.window_aux _ _ T (some start) _ _ (Q.closed_reach T none)
    dep blk (P.layer T start D k)).trans (Nat.mul_le_mul_left _ (Nat.sub_le _ _))

/-- The supervisor's separated layer count, now under weighted prefix
hypotheses only. Include at most one witness for a layer. -/
theorem cheap_separated (hD : 0 < D) (J : Finset (Node S))
    (apart : ∀ x ∈ J, ∀ y ∈ J, x.1 < y.1 + allowance D k → y.1 < x.1 + allowance D k → x = y)
    (witness : ∀ x ∈ J, P.marked x ∧ ∃ c < allowance D k, P.Walk T start D x.1 x.2 c) :
    J.card ≤ (Fintype.card S + k).choose (Fintype.card S) := by
  let Q := P.bounded T start D k
  let f (x : Node S) : Node (Option S) := (x.1,some x.2)
  have inj : Function.Injective f := by
    intro x y h
    simp [f] at h
    exact Prod.ext h.1 h.2
  have sep : ∀ x ∈ J.image f, ∀ y ∈ J.image f, x.1 < y.1 + allowance D k →
      y.1 < x.1 + allowance D k → x = y := by
    intro x hx y hy a b
    obtain ⟨u,hu,rfl⟩ := mem_image.mp hx
    obtain ⟨v,hv,rfl⟩ := mem_image.mp hy
    exact congrArg f (apart u hu v hv a b)
  obtain ⟨dep,blk⟩ := P.budgets T start D k hD
  have lim := Q.separated_aux (J.image f) _ sep _ T (some start) _ _
    (Q.closed_reach T none) dep blk (P.layer T start D k)
  rw [← card_image_of_injective J inj]
  refine le_trans (card_le_card ?_) lim
  intro x hx
  obtain ⟨u,hu,rfl⟩ := mem_image.mp hx
  obtain ⟨mark,c,lt,pre⟩ := witness u hu
  exact mem_filter.mpr ⟨mem_sdiff.mpr ⟨P.keep_cheap T start D _ pre lt,
    by simp [f,Q,P.dead]⟩,hx,by simpa [Q,f,bounded,marked,prune] using mark⟩

#print axioms chosen_count
#print axioms cheap_separated
end
end Plan
end Adaptive
