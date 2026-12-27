import Semantic
import Blocks

/-!
Prefix weights in the fixed-table plan. Time counts down. Adapt the
shortest-prefix construction of sb-reread/Shortest.lean at
c3d5a28b33a7af5513a99d3e753a6229c2467d1d to price both resources.
A prefix ends just before the named gate. A transition out of a marked
block costs D extra. The terminal vertex is unmarked.
-/

namespace Adaptive.Plan
variable {n : ℕ} {S : Type} (P : Plan n S) (T : ℕ) (start : S) (D : ℕ)

def price (t : ℕ) (s y : S) :=
  P.charge (t+1) s + D * P.endsBlock t s y

inductive Walk : ℕ → S → ℕ → Prop
  | init : Walk T start 0
  | step {t s c} (pre : Walk (t+1) s c) (b : Bool) :
      Walk t (P.edge (t+1) s b) (c + P.price D t s (P.edge (t+1) s b))

noncomputable section
open scoped Classical

def best (t : ℕ) (s : S) : ℕ :=
  if h : ∃ c, P.Walk T start D t s c then Nat.find h else 0

theorem least {t : ℕ} {s : S} {c : ℕ} (h : P.Walk T start D t s c) :
    P.Walk T start D t s (P.best T start D t s) ∧ P.best T start D t s ≤ c := by
  have ex : ∃ d, P.Walk T start D t s d := ⟨c,h⟩
  rw [best,dif_pos ex]
  exact ⟨Nat.find_spec ex,Nat.find_min' ex h⟩

theorem root_price : P.best T start D T start = 0 :=
  Nat.eq_zero_of_le_zero (P.least T start D Walk.init).2

variable (H : ℕ)

def tight (t : ℕ) (s y : S) :=
  P.best T start D t y < H ∧
    P.best T start D t y = P.best T start D (t+1) s + P.price D t s y

/-- One extra absorbing state is used only in the counting argument. -/
def prune : Plan n (Option S) where
  ask t x := x.bind (P.ask t)
  go u x b := x.bind fun s =>
    let y := P.go u s b
    if P.tight T start D H (u-1) s y then some y else none

theorem prune_edge (t : ℕ) (s : S) (b : Bool) :
    (P.prune T start D H).edge (t+1) (some s) b =
      if P.tight T start D H t s (P.edge (t+1) s b)
      then some (P.edge (t+1) s b) else none := by
  rfl

theorem prune_dead (t : ℕ) : (P.prune T start D H).depth t none = 0 ∧
    (P.prune T start D H).blocks t none = 0 := by
  let Q := P.prune T start D H
  induction t with
  | zero => exact ⟨rfl,rfl⟩
  | succ t ih =>
    have edge0 (b : Bool) : Q.edge (t+1) none b = none := rfl
    have cost : Q.endsBlock t none none = 0 := by simp [Q,endsBlock,marked,prune]
    change Q.depth (t+1) none = 0 ∧ Q.blocks (t+1) none = 0
    change Q.depth t none = 0 ∧ Q.blocks t none = 0 at ih
    simp only [depth,blocks,edge0,cost,ih.1,ih.2,show Q.ask (t+1) none = none from rfl]
    simp

/-- In the pruned graph each test costs one. Every complete marked
block except possibly the last costs D more, since the last one can
end on an edge that was redirected to the absorbing state. -/
theorem remaining {t : ℕ} {s : S} (live : P.best T start D t s < H) :
    let Q := P.prune T start D H
    Q.depth t (some s) + P.best T start D t s ≤ H ∧
    D * Q.blocks t (some s) + P.best T start D t s < H + D := by
  let Q := P.prune T start D H
  induction t generalizing s with
  | zero => simp [depth,blocks]; omega
  | succ t ih =>
    let cost := P.best T start D (t+1) s
    have step (b : Bool) :
        let dst := Q.edge (t+1) (some s) b
        P.charge (t+1) s + Q.depth t dst + cost ≤ H ∧
        D * (Q.endsBlock t (some s) dst + Q.blocks t dst) + cost < H+D := by
      dsimp only
      rw [show Q.edge (t+1) (some s) b = _ from P.prune_edge T start D H t s b]
      split
      · rename_i ok
        obtain ⟨lt,eq⟩ := ok
        let y := P.edge (t+1) s b
        have ch : Q.endsBlock t (some s) (some y) = P.endsBlock t s y := by
          simp [Q,endsBlock,marked,prune]
        obtain ⟨dep,blk⟩ := ih lt
        rw [eq,price] at dep blk
        rw [ch,Nat.mul_add]
        unfold Q cost y
        omega
      · obtain ⟨dep,blk⟩ := P.prune_dead T start D H t
        have last : Q.endsBlock t (some s) none ≤ 1 := by unfold endsBlock; split <;> omega
        have tiny : P.charge (t+1) s ≤ 1 := by unfold charge; split <;> omega
        have room : cost < H := live
        have none0 : Q.blocks t none = 0 := blk
        simp only [none0,Nat.add_zero]
        have le := Nat.mul_le_mul_left D last
        rw [Nat.mul_one] at le
        change Q.depth t none = 0 at dep
        omega
    have l := step false
    have r := step true
    change Q.depth (t+1) (some s) + cost ≤ H ∧ D * Q.blocks (t+1) (some s) + cost < H+D
    rw [depth,blocks]
    change P.charge (t+1) s + _ + cost ≤ H ∧ _
    dsimp only at *
    constructor
    · omega
    · generalize Q.endsBlock t (some s) (Q.edge (t+1) (some s) false) +
        Q.blocks t (Q.edge (t+1) (some s) false) = x at *
      generalize Q.endsBlock t (some s) (Q.edge (t+1) (some s) true) +
        Q.blocks t (Q.edge (t+1) (some s) true) = y at *
      rcases le_total x y with h|h
      · rw [max_eq_right h]; exact r.2
      · rw [max_eq_left h]; exact l.2

variable [DecidableEq S]

theorem keep_best {t : ℕ} {s : S} {c : ℕ} (h : P.Walk T start D t s c)
    (eq : P.best T start D t s = c) (left : c < H) :
    (t,some s) ∈ (P.prune T start D H).reach T (some start) := by
  induction h with
  | init => exact (P.prune T start D H).root _ _
  | @step t s c pre b ih =>
    obtain ⟨w,le⟩ := P.least T start D pre
    have bound := (P.least T start D (w.step b)).2
    have pe : P.best T start D (t+1) s = c := by omega
    have parent := ih pe (by omega)
    have child := (P.prune T start D H).child_reach T (some start) parent b
    have keep : P.tight T start D H t s (P.edge (t+1) s b) := ⟨by omega,by omega⟩
    rw [P.prune_edge,if_pos keep] at child
    exact child

theorem keep_cheap {t : ℕ} {s : S} {c : ℕ} (h : P.Walk T start D t s c)
    (left : c < H) :
    (t,some s) ∈ (P.prune T start D H).reach T (some start) := by
  obtain ⟨w,le⟩ := P.least T start D h
  exact P.keep_best T start D H w rfl (le.trans_lt left)

#print axioms remaining
#print axioms keep_cheap
end
end Adaptive.Plan
