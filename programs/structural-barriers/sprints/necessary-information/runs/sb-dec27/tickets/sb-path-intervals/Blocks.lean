import Reach

/-!
Consecutive address tests in the restricted layered graph. Time counts
down. Charge the last test in each maximal block, including a test in
the last layer. The count is allowed to depend on all possible replies.
-/

namespace Adaptive
open Finset

def capacity (d b w : ℕ) := d * ((w+b).choose b - 1)

theorem capacity_step (d b w : ℕ) :
    capacity d (b+1) (w+1) = d + capacity d b (w+1) + capacity d (b+1) w := by
  have a : 0 < (w+1+b).choose b := Nat.choose_pos (by omega)
  have e : 0 < (w+(b+1)).choose (b+1) := Nat.choose_pos (by omega)
  have h : (w+1+(b+1)).choose (b+1) - 1 =
      1 + ((w+1+b).choose b - 1) + ((w+(b+1)).choose (b+1) - 1) := by
    rw [show w+1+(b+1) = w+(b+1)+1 by omega, Nat.choose_succ_succ,
      show w+1+b = w+(b+1) by omega]
    rw [show w+1+b = w+(b+1) by omega] at a
    simp only [Nat.succ_eq_add_one]
    omega
  unfold capacity
  rw [h, Nat.mul_add, Nat.mul_add, Nat.mul_one]

namespace Plan
variable {n : ℕ} {S : Type} (P : Plan n S)

def endsBlock (t : ℕ) (s y : S) : ℕ :=
  if P.marked (t+1,s) ∧ ¬ P.marked (t,y) then 1 else 0

def blocks : ℕ → S → ℕ
  | 0, _ => 0
  | t+1, s =>
    let via := fun b => let y := P.edge (t+1) s b
                        P.endsBlock t s y + blocks t y
    max (via false) (via true)

theorem branch_blocks (t : ℕ) (s : S) (b : Bool) :
    P.endsBlock t s (P.edge (t+1) s b) + P.blocks t (P.edge (t+1) s b) ≤
      P.blocks (t+1) s := by
  rw [blocks]
  cases b
  · exact le_max_left _ _
  · exact le_max_right _ _

theorem branch_depth (t : ℕ) (s : S) (b : Bool) :
    (if P.marked (t+1,s) then 1 else 0) + P.depth t (P.edge (t+1) s b) ≤
      P.depth (t+1) s := by
  rw [depth]
  simp only [marked, decide_eq_true (Nat.succ_pos t), Bool.true_and]
  apply Nat.add_le_add_left
  cases b
  · exact le_max_left _ _
  · exact le_max_right _ _

theorem blocks_pos {t : ℕ} {s : S} (test : P.marked (t,s)) :
    0 < P.blocks t s := by
  induction t generalizing s with
  | zero => simp [marked] at test
  | succ t ih =>
    have h := P.branch_blocks t s false
    by_cases next : P.marked (t,P.edge (t+1) s false)
    · have := ih next
      omega
    · simp [endsBlock,test,next] at h
      omega

variable [DecidableEq S]

theorem below_cost {x : Node S} {t : ℕ} {s : S} (h : x ∈ P.reach t s) :
    P.blocks x.1 x.2 ≤ P.blocks t s ∧ P.depth x.1 x.2 ≤ P.depth t s := by
  induction t generalizing s with
  | zero => simp only [reach,mem_singleton] at h; simp [h]
  | succ t ih =>
    have one (b : Bool) (hb : x ∈ P.reach t (P.edge (t+1) s b)) :
        P.blocks x.1 x.2 ≤ P.blocks (t+1) s ∧ P.depth x.1 x.2 ≤ P.depth (t+1) s := by
      have := ih hb
      have := P.branch_blocks t s b
      have := P.branch_depth t s b
      omega
    rw [reach,mem_insert,mem_union] at h
    rcases h with rfl | l | r
    · exact ⟨le_rfl,le_rfl⟩
    · exact one false l
    · exact one true r

/-- Cut at a common distance from a marked root. If the first edge
leaves the block we have paid already. Otherwise the available depth
decreases and we apply the same argument to the marked child. -/
theorem block_drop {x : Node S} {t : ℕ} {s : S} (test : P.marked (t,s))
    (h : x ∈ P.reach t s) (gap : x.1 + P.depth t s ≤ t) :
    P.blocks x.1 x.2 < P.blocks t s := by
  induction t generalizing s with
  | zero => simp [marked] at test
  | succ t ih =>
    have one (b : Bool) (hb : x ∈ P.reach t (P.edge (t+1) s b)) :
        P.blocks x.1 x.2 < P.blocks (t+1) s := by
      have d := P.branch_depth t s b
      rw [if_pos test] at d
      have v := P.branch_blocks t s b
      by_cases next : P.marked (t,P.edge (t+1) s b)
      · have := ih next hb (by omega)
        omega
      · rw [endsBlock,if_pos ⟨test,next⟩] at v
        have := P.below_cost hb
        omega
    rw [reach,mem_insert,mem_union] at h
    rcases h with rfl | l | r
    · have d := P.branch_depth t s false
      rw [if_pos test] at d
      simp only at gap
      omega
    · exact one false l
    · exact one true r

#print axioms block_drop
end Plan
end Adaptive
